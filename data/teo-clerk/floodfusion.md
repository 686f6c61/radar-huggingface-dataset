# teo-clerk/floodfusion

## Resumen

floodfusion v1.2 es un modelo de segmentación semántica de imágenes de radar Sentinel-1 diseñado para la generación de mapas de extensión de inundaciones en situaciones de emergencia. Lo desarrolla teo-clerk y se distribuye bajo licencia CC BY 4.0 como un sistema completo (pesos más código de inferencia) pensado para su uso por analistas de cartografía rápida tras un evento de inundación. El modelo no es un LLM sino una red de segmentación binaria de agua/no-agua que combina retrodispersión radar con información óptica cuando está disponible.

La arquitectura, denominada "row 21" en el repositorio, es una red de fusión SAR-óptica mediante cross-attention, complementada con información de terreno y una referencia estacional de Sentinel-1 (la mediana de retrodispersión de la misma órbita alrededor de la misma fecha del año anterior y su diferencia). Cada semilla pesa 72,7 MB, lo que lo convierte en un modelo muy ligero que puede ejecutarse en CPU. Se entrenó con 7.006 recortes (chips) de 138 inundaciones agrupadas en 81 localizaciones, usando las anotaciones de Kuro Siwo y GEOID-Flood.

Su relevancia actual radica en que se publica como un modelo "congelado" para una prueba ciega pre-registrada sobre activaciones del Copernicus Emergency Management Service, con resultados descriptivos ya publicados (macro IoU de 0,417 en 38 activaciones vistas) y con la prueba confirmatoria sellada hasta 2027. Es un caso poco habitual de modelo de teledetección con protocolo de evaluación pre-registrado y umbral de decisión derivado de una relación de costes explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación con fusión SAR-óptica mediante cross-attention, contexto de terreno y referencia estacional Sentinel-1 (row 21) |
| Parametros totales | no disponible (peso por semilla: 72,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, `best.pt`); no se documentan cuantizaciones |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, cargable con `torch.load(..., weights_only=True)`) |
| Pipeline | image-segmentation |
| Tarea | Segmentación semántica binaria de inundación (agua/no-agua) |
| Semillas publicadas | 42, 43, 44 |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La red emplea una fusión por cross-attention entre las bandas de radar Sentinel-1 (RTC) y las bandas ópticas de Sentinel-2 cuando están claras, incorporando además capas de terreno (Copernicus DEM, JRC surface water, ESA WorldCover) y una referencia estacional: la mediana de retrodispersión de la misma órbita alrededor de la misma fecha del año anterior y el cambio respecto a ella. Esta referencia estacional es la innovación técnica más destacable, ya que permite al modelo distinguir cambios anómalos de retrodispersión frente a la variabilidad normal del terreno.

El entrenamiento utilizó 7.006 chips provenientes de 138 inundaciones agrupadas en 81 localizaciones, con etiquetas de Kuro Siwo (Bountos et al., NeurIPS 2024) y GEOID-Flood (Chiriaco et al., 2026), ambas bajo CC BY 4.0. La calibración se realizó mediante temperature scaling ajustado sobre grupos de validación retenidos, con una calibración separada para ventanas sin óptica utilizable. El umbral de decisión τ* = 0,25 se deriva de una relación de costes declarada de 3 entre falsos negativos y falsas alarmas. Se publican tres semillas con sus configuraciones completas y hashes en `SHA256SUMS`, coincidentes con el manifiesto de congelación (`reports/v12_freeze.json`, tag `v1.2.0-freeze`). La versión 1.3 probó un ajuste fino sobre etiquetas de Copernicus EMS, pero bajo una regla de adopción fijada de antemano el modelo ajustado obtuvo menor macro IoU (0,380 frente a 0,421 sobre 38 activaciones) y no se adoptó.

## Capacidades

- Segmentación binaria de extensión de inundación a partir de un pase de Sentinel-1, generando mapas en formato COG, ítems STAC y polígonos de inundación por tesela.
- Fusión multimodal: usa radar Sentinel-1 como fuente principal y Sentinel-2 óptico solo donde está claro.
- Incorporación de contexto de terreno (DEM, aguas superficiales JRC, cobertura terrestre ESA WorldCover).
- Referencia estacional automática de Sentinel-1 para detectar cambios anómalos de retrodispersión.
- Calibración de probabilidades con temperature scaling y umbral operativo τ* = 0,25 derivado de una relación de costes declarada.
- Generación de máscaras de exclusión y banda de baja confianza junto con cada producto.
- Inferencia en CPU suficiente para generar mapas de cualquier lugar y fecha.
- Reproducción bit a bit del stack de entrada del benchmark (14 bandas idénticas en una tesela replicada, EMSR683 AOI02).

## Casos de uso

- Cartografía rápida de inundaciones tras un evento: el modelo genera una primera estimación de extensión de agua a partir del primer pase de Sentinel-1, que un analista revisa en las zonas marcadas y de baja confianza. Es adecuado por su latencia baja (CPU) y su calibración orientada a minimizar falsos negativos.
- Cribado de grandes áreas: permite priorizar qué zonas de un país o cuenca necesitan inspección manual tras lluvias intensas, usando la referencia estacional para discriminar cambios reales de retrodispersión.
- Integración en pipelines de Copernicus EMS: el comando `live map` produce capas COG y ítems STAC directamente consumibles por visores y sistemas de gestión de emergencias.
- Monitorización operativa programada: la página `live.html` del proyecto muestra mapas generados por un trabajo programado con estos pesos, lo que demuestra su uso en producción continua.
- Análisis de zonas sin cobertura óptica: la calibración específica para ventanas sin óptica utilizable permite generar mapas en condiciones de nubosidad total, donde los modelos basados solo en Sentinel-2 fallarían.
- Investigación en teledetección: sirve como referencia reproducible (tres semillas, hashes, configuración completa) para comparar métodos de fusión SAR-óptica y de calibración en segmentación de inundaciones.
- Evaluación comparativa frente a productos operativos: permite contrastar mapas propios con Copernicus Global Flood Monitoring sobre las mismas teselas, con métricas documentadas.

## Benchmarks y rendimiento

Resultados sobre las 38 activaciones de inundación de Copernicus EMS de 2023-26 dibujadas sobre satélites radar (EMSR664 excluida), puntuadas una sola vez tras la congelación (`reports/v12_cems_rebuilt.md`):

| Modelo | Macro IoU en τ* | IoU con umbral oráculo | AP |
|---|---|---|---|
| Este modelo (v1.2, row 21) | 0,417 | 0,468 | 0,598 |
| TerraMind-base + LoRA, entrenado igual | 0,405 | 0,446 | 0,583 |
| Mejor de v1.1 (fusión, etiquetas Kuro Siwo) | 0,407 | 0,438 | 0,527 |
| Línea base física (umbrales sobre cambio de retrodispersión) | 0,373 | — | — |

En las 34 de esas inundaciones cubiertas por Copernicus Global Flood Monitoring, el modelo obtiene 0,419 frente a 0,321 de GFM; solo la diferencia frente a GFM es significativa (`reports/v12_cems_seen_tests.md`). El techo de referencia (dos delineaciones de Copernicus EMS de la misma zona separadas como máximo 24 horas) es de 0,520 macro IoU sobre 34 activaciones vistas (`reports/reference_ceiling.md`). La prueba confirmatoria con activaciones desde EMSR899 está sellada hasta alcanzar 20 activaciones en 15 clústeres o hasta el 31 de diciembre de 2027 (`reports/protocol_v1_2.md`).

## Requisitos de hardware

- VRAM estimada: muy baja; cada semilla pesa 72,7 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para cargar el modelo (prácticamente cualquiera) es válida. La ejecución documentada es en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 4090, RTX 3060, etc.), aunque no es necesario.
- Opciones de despliegue: el proyecto usa `uv` con el paquete `floodfusion` (comandos `weights` y `live`), disponible desde la release v1.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; se documenta que una ejecución en CPU reproduce la IoU de la ejecución en GPU almacenada (0,414 en el stack del benchmark, 0,421 en el stack live sobre los mismos píxeles).
- Almacenamiento: repo de 0,2 GB; los mapas se generan leyendo Sentinel-1 RTC, Copernicus DEM, JRC surface water, ESA WorldCover y Sentinel-2 desde Microsoft Planetary Computer.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Macro IoU (38 activaciones EMS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| floodfusion v1.2 (row 21) | Segmentación SAR-óptica con referencia estacional | 72,7 MB por semilla | no aplica | 0,417 | CC BY 4.0 | Pesos en HF + código en GitHub |
| TerraMind-base + LoRA | Modelo fundacional geoespacial ajustado | no disponible | no aplica | 0,405 | no disponible en la información | no disponible |
| floodfusion v1.1 | Fusión SAR con etiquetas Kuro Siwo | no disponible | no aplica | 0,407 | CC BY 4.0 (versión previa) | no disponible como pesos actuales |
| Copernicus GFM | Producto operativo de monitorización global | no aplica (producto) | no aplica | 0,321 (34 activaciones) | Servicio Copernicus | Producto operativo |

## Limitaciones y advertencias

- El radar C-band no ve agua bajo dosel cerrado ni entre edificios: en bosque denso y suelo urbanizado el modelo marca "no cartografiable de forma fiable", y "seco" allí significa "no visto".
- Excluye sombras radar y layover; esas zonas no se evalúan.
- No estima profundidad, daños ni impacto: el mapa es una instantánea en el momento de la adquisición.
- No debe usarse para denegar asistencia a una zona marcada como "seca" bajo dosel, en ciudad, en sombra radar o fuera de la ventana de adquisición.
- Modos de fallo documentados en `MODEL_CARD.md`: nubosidad parcial, transferencia del umbral y agua agitada por viento.
- El umbral τ* = 0,25 depende de una relación de costes declarada (3:1 falsos negativos frente a falsas alarmas); cambiarla exige recalibrar.
- La calibración para ventanas sin óptica es separada y puede comportarse de forma distinta a la calibración principal.
- La prueba confirmatoria aún no ha concluido; los resultados publicados son descriptivos sobre inundaciones vistas y no deben interpretarse como validación prospectiva.
- El modelo es específico de Sentinel-1 y de las fuentes auxiliares indicadas; no se ha validado con otros sensores radar.
- Licencia CC BY 4.0: permite uso comercial con atribución; deben respetarse las atribuciones de Kuro Siwo y GEOID-Flood.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teo-clerk/floodfusion
- Repositorio GitHub: https://github.com/teo-clerk/floodfusion
- Release v1.3.0: https://github.com/teo-clerk/floodfusion/tree/v1.3.0
- Página de mapas en vivo: https://teo-clerk.github.io/floodfusion/live.html
- Model card completa en el repositorio: https://github.com/teo-clerk/floodfusion/blob/main/MODEL_CARD.md
- Anotaciones Kuro Siwo: `Orion-AI-Lab/KuroSiwo-annotations@b930dd27` (Bountos et al., NeurIPS 2024)
- Dataset GEOID-Flood: https://huggingface.co/datasets/links-ads/geoid-flood (Chiriaco et al., 2026)
