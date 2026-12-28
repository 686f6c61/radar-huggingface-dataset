# Neurobrix/CogVideoX-5b-I2V-nbx

## Resumen

CogVideoX-5b-I2V-nbx es una adaptacion del modelo de generacion de video a partir de imagen CogVideoX-5b-I2V de Zhipu AI (zai-org), redistribuida por Neurobrix con un formato propio orientado a inferencia local sobre Triton. El modelo original convierte una imagen fija, junto a un prompt de texto, en un clip de video coherente temporalmente. Esta variante cambia el runtime de ejecucion, no el modelo base, y anade la etiqueta `nbx` y la libreria `neurobrix` para cargar los pesos.

El modelo base pertenece a la familia CogVideoX, con arquitectura de difusion (DiT, diffusion transformer) condicionada por texto e imagen. El repo ocupa 23,5 GB, coherente con pesos en precision bf16/fp16 del modelo de 5.000 millones de parametros. La relevancia actual es que permite ejecutar image-to-video en infraestructura propia sin depender de APIs cerradas, aunque el acceso esta restringido y la licencia impone condiciones especificas.

No se dispone de informacion detallada sobre la composicion del dataset, la longitud de contexto (no aplica en el sentido de LLM) ni los idiomas, por lo que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para image-to-video; modelo base CogVideoX-5b-I2V |
| Parametros totales | 5.000 millones (segun nombre del modelo base CogVideoX-5b-I2V) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: generacion de video) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en bf16/fp16 previsiblemente |
| Idiomas soportados | no disponibles |
| Licencia | cogvideox-license (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | formato nbx propio de la libreria neurobrix; repo de 23,5 GB |

## Arquitectura y entrenamiento

El modelo base zai-org/CogVideoX-5b-I2V es un transformer de difusion (DiT) que condiciona la generacion en una imagen de entrada y un prompt textual. Por tanto, la tarea no es generacion de texto sino sintesis de video a partir de una imagen, tipicamente con un numero de fotogramas y una resolucion fijos determinados por la configuracion del pipeline image-to-video.

Esta variante nbx modifica la capa de ejecucion mediante Triton, orientada a inferencia local. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF/DPO (no aplica en difusion) ni sobre innovaciones especificas introducidas por Neurobrix mas alla del soporte local con Triton.

## Capacidades

- Generacion de video a partir de una imagen fija y un prompt de texto (pipeline image-to-video).
- Coherencia temporal entre fotogramas inherente al modelo base CogVideoX.
- Condicionamiento textual para controlar el contenido y el movimiento del clip.
- Ejecucion local mediante runtime Triton (etiquetas triton, local-inference, nbx).
- No se han documentado capacidades de tool calling, agentes, vision analitica, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Animacion de imagenes de producto para e-commerce: a partir de una foto de catalogo se genera un clip corto con movimiento, reduciendo coste frente a produccion audiovisual tradicional.
- Creacion de contenido para redes sociales: convertir ilustraciones o fotografias en clips de video con un prompt descriptivo, con inferencia local para controlar la privacidad de los materiales.
- Prototipos de storyboards y previsualizacion: generar variaciones de una escena a partir de keyframes para validar direccion de arte antes de la produccion.
- Enriquecimiento de material educativo: animar diagramas o ilustraciones estaticas para explicar procesos en cursos y presentaciones.
- Escenarios de simulacion visual: generar clips sinteticos a partir de imagenes de referencia para pruebas de percepción en sistemas de vision.
- Procesos creativos en agencias: usar el modelo en local con runtime Triton para iterar sobre imagenes fijas sin subir material sensible a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 5.000 millones de parametros en bf16/fp16 el modelo base tipicamente requiere del orden de 12-16 GB de VRAM en inferencia, pero este dato no figura en la ficha.
- GPU recomendadas: no disponible. Para un DiT de 5B se suele usar A100 40/80 GB o H100; en consumer GPU de 24 GB (RTX 4090) puede requerir cuantizacion u optimizaciones adicionales.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: libreria neurobrix con backend Triton (etiquetas nbx, triton, local-inference). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son runtimes habituales para difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/CogVideoX-5b-I2V-nbx | 5.000 M | Image-to-video | cogvideox-license (restringida) | Gated en HF |
| zai-org/CogVideoX-5b-I2V (base) | 5.000 M | Image-to-video | cogvideox-license | HF |
| Otros modelos de video | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia cogvideox-license: revisar condiciones para uso comercial antes de llevarlo a produccion.
- Riesgo de artefactos visuales e incoherencias temporales propios de la generacion de video con difusion; no dispone de datos de evaluacion en esta ficha.
- Idiomas soportados no especificados; el prompt dual chino/ingles del modelo base no esta confirmado aqui.
- Runtime especifico neurobrix + Triton: no es compatible con los pipelines estandar de difraccion sin adaptacion.
- No se ha verificado el rendimiento ni el consumo de recursos en esta ficha; las cifras de VRAM son orientativas y no provienen de la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurobrix/CogVideoX-5b-I2V-nbx
- Modelo base: https://huggingface.co/zai-org/CogVideoX-5b-I2V
