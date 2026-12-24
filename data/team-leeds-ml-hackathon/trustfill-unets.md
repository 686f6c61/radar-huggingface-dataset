# team-leeds-ml-hackathon/trustfill-unets

## Resumen

Trust the Fill: U-Nets for uncertainty-aware inpainting of AFM images es un conjunto de pesos publicados por el equipo de Leeds para el reto 1.27 del ML for Microscopy Hackathon. El modelo resuelve un problema concreto de microscopía de fuerza atómica (AFM): reconstruir los píxeles ausentes de una imagen de altura de 256 × 256 y, además, devolver para cada píxel una estimación de incertidumbre (media y desviación típica). Es relevante porque los datos de AFM contienen habitualmente huecos por líneas de escaneo perdidas, lagos, blobs, píxeles descartados o cortes de escaneo incompletos, y en un contexto científico no basta con rellenar: hay que saber cuánto fiarse del relleno.

El repositorio agrupa ocho variantes de una U-Net residual de 7,8 M de parámetros (con distintas recetas de entrenamiento y datos extra) y una variante adicional, U-FRIN, una red de inpainting con convoluciones de Fourier en los niveles gruesos. Cada modelo predice un relleno base al que se le aplica una corrección y una desviación típica calibrada mediante un factor escalar (`calibration.json`). El modelo está entrenado exclusivamente con imágenes de altura de AFM de láminas finas con licencias abiertas.

La ficha describe un modelo de visión especializado (no es un modelo de lenguaje): no tiene ventana de contexto ni capacidades de texto, y sus métricas se expresan en CRPS normalizado y cobertura de intervalos, no en benchmarks de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual (7,8 M parámetros) con pre-relleno biharmonic; U-FRIN: U-Net con convoluciones de Fourier en niveles gruesos |
| Parametros totales | 7,8 M (U-Net residual); U-FRIN: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada 256 × 256, con altura y anchura divisibles por 16 |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`model.pt`, `best.pt`), más `calibration.json`, `run_config.json` y `target_calibration.json` |

## Arquitectura y entrenamiento

La U-Net residual opera en cuatro pasos: se escala la imagen al rango 0-1 usando solo los píxeles visibles, se rellenan los huecos con una interpolación biharmonic, la U-Net predice una corrección sobre ese pre-relleno y una desviación típica, y por último ambos se reescalan a las unidades de la imagen, multiplicando la desviación por un factor k de `calibration.json` ajustado sobre las imágenes de validación. El entrenamiento usa pérdida CRPS gaussiana, Adam con tasa de aprendizaje cosenoidal, pesos EMA, recortes aleatorios de 256 × 256, cuatro tipos de flip que preservan la horizontalidad de las líneas de escaneo y una máscara aleatoria de estilo challenge distinta en cada época. Las variantes `_avg` comparten los mismos pesos y solo vuelven a elegir k promediando las nueve métricas del reto, lo que acerca la cobertura al 90 %.

U-FRIN es una red de inpainting con residual de Fourier propuesta por Wang: es una U-Net con convoluciones de Fourier en sus niveles más gruesos (de modo que ve la imagen completa de una vez), recibe el tipo de máscara y predice media y varianza, con una escala de desviación distinta por tipo de máscara. Se entrenó solo con datos externos de altura AFM y sus escalas se ajustaron con muestras auto-supervisadas de las imágenes del reto. Los datos de entrenamiento son abiertos: escaneos AFM reales de figshare (diamante dopado con boro de Cardiff, diamante sobre AlN, películas de TiO2/ZnO de DTU, MAPbI3 y LEDs de perovskita de Sheffield, películas BA2MAPb2I7), escaneos extra de láminas finas (CsPbBr3, BaSnO3 dopado con La, láminas de látex) y 74 imágenes sintéticas generadas por Priyanga Gnanasekar; U-FRIN usa afMLevel y Rajan2025-TiSe2.

## Capacidades

- Reconstrucción de píxeles ausentes (inpainting) en imágenes de altura AFM de 256 × 256.
- Cuantificación de incertidumbre por píxel: devuelve media (relleno) y desviación típica (certeza).
- Manejo de los seis tipos de datos ausentes del reto: líneas de escaneo, líneas aleatorias, lagos, blobs, píxeles caídos y cutoff (escaneo incompleto).
- U-FRIN incorpora además la condición del tipo de máscara y una escala de desviación específica por tipo.
- Salida gaussiana calibrada: la desviación se escala con un factor k ajustado en validación.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión genérica, tool calling, capacidades de agente ni multilingüismo: es un modelo de imagen especializado.

## Casos de uso

- Reconstrucción de líneas de escaneo perdidas en AFM: las U-Net residuales rellenan las líneas ausentes partiendo de un pre-relleno biharmonic y estiman una desviación por píxel, lo que permite marcar las zonas reconstruidas con baja confianza antes de medir rugosidades.
- Análisis de topografía de láminas finas: cuando el escaneo tiene lagos o blobs (huecos grandes), el modelo rellena la superficie y reporta la incertidumbre, útil para descartar o ponderar regiones en el cálculo de parámetros morfológicos.
- Control de calidad en pipelines de adquisición AFM: los píxeles caídos se reconstruyen y la desviación típica se usa como criterio automático para repetir un escaneo o aceptarlo.
- Tratamiento de escaneos incompletos (cutoff): en la zona faltante el modelo devuelve una superficie suave con incertidumbre, lo que permite delimitar la región fiable frente a la extrapolada.
- Selección de variante según la métrica objetivo: las versiones `_avg` alcanzan cobertura cercana al 90 % (0,89-0,90) y son preferibles cuando importa la calibración; las versiones ajustadas a CRPS (0,0237-0,0242 en validación) son preferibles cuando importa la precisión puntual.
- Evaluación comparativa de métodos de inpainting científicos: el repositorio incluye puntuaciones frente a process gaussiano (0,0231 en el servidor del reto) e interpolación biharmonic (0,035), útil como línea base reproducible.
- Incremento de datos y aumento de la cobertura de muestras en estudios de microscopía: la variante entrenada con datos extra o sintéticos permite reconstruir regiones ausentes sin recapturar la muestra.

## Benchmarks y rendimiento

Validación: 23 escaneos AFM reales retenidos × 6 tipos de máscara (138 imágenes), CRPS dividido por el rango de datos de cada imagen. Los dos modelos de Luke se puntuaron en una partición ligeramente distinta, por lo que sus números no son estrictamente comparables.

| Modelo | Épocas / datos | Escala de std elegida en | CRPS validación | Cobertura al 90 % |
|---|---|---|---|---|
| residual_learning_unet_crps | 75 épocas | CRPS | 0,0240 | 0,85 |
| residual_learning_unet_avg | 75 épocas | promedio de 9 métricas | 0,0242 | 0,89 |
| residual_learning_unet_150ep | 150 épocas | CRPS | 0,0237 | 0,84 |
| residual_learning_unet_150ep_avg | 150 épocas | promedio de 9 métricas | 0,0239 | 0,89 |
| residual_learning_unet_extra_data | + 71 escaneos AFM abiertos de láminas finas | CRPS | 0,0239 | 0,85 |
| residual_learning_unet_extra_data_avg | idem | promedio de 9 métricas | 0,0242 | 0,90 |
| residual_learning_unet_synthetic_data | + 74 imágenes AFM sintéticas | CRPS | 0,0239 | 0,87 |
| residual_learning_unet_synthetic_data_avg | idem | promedio de 9 métricas | 0,0240 | 0,90 |
| ufrin | solo datos AFM externos | por tipo de máscara | no disponible | no disponible |

Puntuaciones del servidor del reto (51 imágenes de topografía, CRPS / rango de datos): 150 épocas 0,0222, extra data 0,0225, U-Net residual de Luke 0,0230; como referencia, el proceso gaussiano del equipo obtuvo 0,0231 y la interpolación biharmonic 0,035.

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB; el tamaño de los pesos corresponde a 7,8 M de parámetros (unas decenas de MB por modelo en FP32), lo que permite inferencia en CPU.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de entrada (256 × 256) y 7,8 M de parámetros, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPUs recomendadas: no hay recomendación del autor. Por tamaño, cualquier RTX 30/40/50, A100, H100 o incluso GPU integrada o CPU es suficiente; no se requieren aceleradores de gran memoria.
- Opciones de despliegue: PyTorch nativo (los pesos son `model.pt` / `best.pt` y se cargan desde el repositorio del equipo, con el código en `unet_implementations/` y `src/trustfill/ml/`). No se documentan exportaciones a ONNX, GGUF ni integración con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trust the Fill residual U-Net | U-Net residual con incertidumbre | 7,8 M | 256 × 256 | CC BY 4.0 | Hugging Face (este repo) |
| Trust the Fill U-FRIN | U-Net con convoluciones de Fourier | no disponible | 256 × 256 | CC BY 4.0 | Hugging Face (este repo) |
| Proceso gaussiano del equipo (línea base) | Método estadístico, no neuronal | no aplica | imágenes AFM | no disponible | Código en el repo del equipo |
| Interpolación biharmonic (línea base) | Método clásico | no aplica | imágenes AFM | no disponible | Código en el repo del equipo |

En el servidor del reto, las U-Net residuales (0,0222-0,0230) superan al proceso gaussiano (0,0231) y a la interpolación biharmonic (0,035) en las 51 imágenes de topografía, si bien el propio equipo indica que el proceso gaussiano se comporta mejor en datos de KPFM y HAADF-STEM. No se dispone de comparación frente a otros modelos neuronales de inpainting publicados.

## Limitaciones y advertencias

- Sesgo de dominio: entrenados solo con imágenes de altura AFM de láminas finas; en los datos de KPFM y HAADF-STEM del reto el proceso gaussiano del equipo funciona mejor.
- Sobreconfianza en líneas de escaneo: aproximadamente el 75-80 % de los valores reales quedan dentro de la banda del 90 % en huecos de líneas de escaneo; también hay cierta sobreconfianza en huecos grandes ("lagos"). Un único factor de escala no corrige ambos problemas; usar las variantes `_avg` si la cobertura importa más que el CRPS.
- Extrapolación en cutoff: lejos de la última línea de escaneo, todos los modelos caen a una superficie suave, con la incertidumbre correspondiente pero sin detalle real.
- Restricción de entrada: la altura y la anchura de la imagen deben ser divisibles por 16.
- Licencia CC BY 4.0: uso comercial permitido con atribución; es necesario acreditar las fuentes de los datos de entrenamiento (figshare, Zenodo y dobles DOI de afMLevel y Rajan2025-TiSe2).
- Riesgo de alucinación estructural: al tratarse de un relleno generativo de píxeles, las regiones reconstruidas no son medidas reales y deben marcarse como inferidas en publicaciones y análisis posteriores.
- Sin benchmarks de NLP ni capacidades de lenguaje: no es aplicable como modelo de texto, código o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/team-leeds-ml-hackathon/trustfill-unets
- Repositorio del equipo: código en `unet_implementations/` y `src/trustfill/ml/`; experimentos de U-FRIN en `experiments/ufrin/` (enlace directo no disponible en la información proporcionada)
- Datos de entrenamiento en figshare: 27277563 (diamante nanocristalino dopado con boro, Cardiff), 27052675 (diamante sobre AlN), 24573367 (TiO2/ZnO, DTU), 31890619 (MAPbI3, Sheffield), 23946990 (LEDs de perovskita), 32923832 (BA2MAPb2I7); extra: 11353655 (CsPbBr3, CC0)
- Datos en Zenodo: 23348710 (BaSnO3 dopado con La, CC BY 4.0), 4641090 (láminas de látex, CC0)
- afMLevel (Heath AFM Lab): doi:10.57967/hf/11026 (CC BY 4.0)
- Rajan2025-TiSe2: doi:10.17630/77f4c81e-a814-46a5-9623-241873b4c603 (CC BY 4.0)
- Créditos: Luke Thomas (U-Net residual y código de entrenamiento), Daniel Eddie Rollins (reentrenamientos), Priyanga Gnanasekar (datos sintéticos), Wang (U-FRIN), equipo Leeds
