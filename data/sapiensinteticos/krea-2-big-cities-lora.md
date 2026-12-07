# Sapiensinteticos/Krea-2-Big-Cities-LoRA

## Resumen
Krea 2 Big Cities · Colossal Cityscapes es un LoRA (adaptador de bajo rango) para generación de imágenes por texto, desarrollado por Sapiensinteticos. Se aplica sobre el modelo base krea/Krea-2-Turbo y su función es muy concreta: transformar descripciones de ciudades en vistas de escala colosal, con arquitectura del tamaño de montañas, bruma apilada en profundidad, luz cálida y multitudes reducidas a grano. No es un modelo generalista, sino un estilo de composición que empuja la escala arquitectónica más allá de lo verosímil.

El adaptador se distribuye en dos variantes de pesos: una para Krea 2 (218 MB) y otra compatible con Z-Image Turbo (162 MB), lo que permite reutilizar el mismo estilo en dos backends distintos. Se publica bajo la licencia propietaria sint-fyi-model-license y se ofrece también como servicio de pago por imagen a través de la API del autor y de un endpoint x402 para agentes.

Su relevancia práctica es la de un LoRA de nicho bien delimitado: resuelve la generación de fondos y escenarios urbanos de gran escala para ilustración, concept art y previsualización, con un disparador único y unos parámetros de inferencia documentados de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image |
| Parametros totales | no disponible (pesos de 162 MB y 218 MB según variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; sin ventana de tokens publicada) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors de precisión completa del adaptador) |
| Idiomas soportados | no disponible (prompts en inglés en todos los ejemplos de la model card) |
| Licencia | sint-fyi-model-license (licencia propietaria, enlace LICENSE.md) |
| Formato de pesos | safetensors (diffusers / ComfyUI) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA entrenado sobre Krea 2 Turbo, un modelo de difusión text-to-image de la familia Krea 2. El LoRA inyecta pesos de bajo rango en las capas del modelo base para sesgar la distribución de salida hacia composiciones de ciudad colosal; no se publica información sobre el número de pasos de entrenamiento, el dataset utilizado, el rango del adaptador ni si hubo algún tipo de ajuste posterior.

La model card documenta los parámetros de inferencia recomendados: disparador `bgctysint` como primera palabra del prompt, fuerza 1.3 (a 1.0 funciona con menos bruma y menos profundidad), 10 pasos, CFG 1, sampler euler / simple y resolución 1344 x 768. La variante para Z-Image Turbo se etiqueta como ZIT 1.0 y la de Krea 2 como Krea 1.0. No se detalla ninguna innovación técnica adicional más allá del propio condicionamiento por disparador y de la instrucción de añadir una frase explícita de escala al final del prompt.

## Capacidades
- Generación de imágenes text-to-image de ciudades y paisajes urbanos con escala arquitectónica exagerada.
- Estilización por tradición arquitectónica: templos de arenisca, agujas góticas, pagodas, iglesias barrocas, cúpulas y minaretes.
- Mezcla de elementos históricos y modernos en la misma escena (tranvías, torres de cristal, ferris, autopistas).
- Control de hora del día y meteorología mediante el prompt (luz de mañana, atardecer, bruma húmeda, cielo despejado).
- Composición de vistas amplias y aéreas, con profundidad atmosférica apilada.
- Compatibilidad con dos backends: Krea 2 Turbo y Z-Image Turbo.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de imagen.
- Capacidades multilingües: no documentadas; los ejemplos están en inglés.

## Casos de uso
- Fondos para ilustración y cómic: generar vistas urbanas de gran escala como fondo de viñeta, aprovechando la profundidad por capas de bruma y la resolución 1344 x 768.
- Concept art de worldbuilding: describir una civilización por su tradición arquitectónica y obtener una ciudad coherente a escala de montaña para bible visual de un proyecto.
- Previsualización de escenarios para cine o animación: iterar sobre hora del día, clima y punto de cámara con pasos bajos (10) y CFG 1, lo que abarata cada prueba.
- Arte de portada y key art: la instrucción de añadir una frase de escala al final del prompt permite controlar el grado de vértigo de la composición.
- Generación de material para juegos: fondos de ciudad para menús, pantallas de carga o ilustración de facciones, con la variante Z-Image Turbo si el pipeline ya usa ese modelo.
- Producción vía API sin GPU: el autor ofrece el estilo como servicio a 0,05 USD por imagen y como endpoint x402 con pago en USDC en Base, útil para agentes que generan imágenes bajo demanda.
- Exploración de estilo en Civitai sin instalación: permite evaluar el LoRA antes de integrarlo en un flujo local con ComfyUI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El adaptador pesa 162 MB (Z-Image Turbo) y 218 MB (Krea 2); el requisito real lo marca el modelo base sobre el que se carga, no el LoRA.
- VRAM estimada: no disponible en la información proporcionada; depende enteramente del modelo base y de su cuantización.
- GPU recomendadas: no disponibles; la model card no especifica hardware.
- No se confirma si cabe en GPU de consumo: la resolución objetivo (1344 x 768) y los 10 pasos con CFG 1 son parámetros moderados, pero sin datos del modelo base no puede afirmarse.
- Opciones de despliegue: ComfyUI (copiar el archivo a `models/loras` y cargarlo sobre Z-Image Turbo o Krea 2), librería diffusers, o la API del autor sin GPU local.
- Latencia y throughput: no disponibles. Como referencia de coste, la API cobra 0,05 USD por imagen.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de otros LoRA de ciudades colosales ni de adaptadores comparables sobre Krea 2 o Z-Image Turbo, y no se han publicado métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias
- El LoRA hace una sola cosa: escala colosal de ciudades. Fuera de ese dominio su utilidad es limitada.
- Las vistas amplias funcionan mejor; en interiores y a pie de calle la escala se reduce y una nave de mercado sigue siendo una nave de mercado.
- Nombrar un monumento famoso devuelve una postal a su tamaño real; hay que describir la arquitectura por tradición, no el landmark.
- El disparador `bgctysint` debe ir como primera palabra del prompt; omitirlo degrada el resultado.
- La fuerza recomendada es 1.3; a 1.0 se pierde bruma y profundidad.
- Licencia propietaria sint-fyi-model-license: es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- No hay información sobre sesgos, riesgo de alucinación visual ni cobertura idiomática; los prompts de ejemplo están en inglés.
- El uso vía API implica dependencia de un tercero y coste por llamada; el endpoint x402 requiere monedero y pago en USDC.
- No se documentan limitaciones de resolución más allá de la recomendada de 1344 x 768.

## Enlaces
- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Big-Cities-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Página en Civitai: https://civitai.com/models/3053843
- Precios de la API: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-big-cities
