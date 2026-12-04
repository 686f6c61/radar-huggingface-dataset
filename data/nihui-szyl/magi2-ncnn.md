# nihui-szyl/magi2-ncnn

## Resumen

MAGI-2 Preview para ncnn Vulkan es una conversión de los pesos del modelo de generación de vídeo de SandAI (sand-ai/MAGI-2-preview) al formato ncnn, empaquetada junto con un ejecutable que permite ejecutar la inferencia sobre la API gráfica Vulkan sin depender de CUDA ni de PyTorch. El objetivo es hacer accesible un modelo de texto-a-vídeo de gran escala en hardware heterogéneo (GPU de escritorio de distintas marcas, incluidas soluciones integradas) mediante un runtime ligero en C++.

El modelo subyacente genera clips de 10 segundos con audio estéreo a partir de un prompt en inglés o de un prompt más un primer fotograma. La vista previa trabaja a 448×256 y 896×512, y un refinador opcional eleva la salida hasta 1920×1080. La arquitectura combina un codificador de texto derivado de Qwen3.5-27B, un transformer de difusión, un VAE de vídeo, un codificador de primer fotograma tomado de Wan2.2 TI2V 5B y un decodificador de audio derivado de Stable Audio Open 1.0.

La relevancia de esta ficha es doble: por un lado documenta un caso poco habitual de port de un modelo de vídeo generativo a ncnn/Vulkan, y por otro advierte de su enorme huella en disco (272 GiB en el conjunto completo) y de la licencia mixta que combina Apache 2.0 con la Stability AI Community License. Es un artefacto de despliegue, no un modelo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion para video: text encoder (basado en Qwen3.5-27B), transformer de difusion, VAE de video, encoder de primer fotograma (Wan2.2 TI2V 5B) y decodificador de audio (Stable Audio Open 1.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos convertidos a formato ncnn; no se documentan niveles de cuantizacion) |
| Idiomas soportados | no disponible (la model card indica que los prompts se introducen en ingles) |
| Licencia | apache-2.0-and-stability-ai-community-license (mixta) |
| Formato de pesos | ncnn (un archivo de parametros y uno de pesos por cada uno de los seis grafos) |
| Resoluciones de salida | 448×256 y 896×512 (preview); 1920×1080 con refinador |
| Duracion del clip | 10 segundos con audio estereo |
| Tamano del repo | 292,1 GB (272,0 GiB en 16 archivos del modelo completo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. Lo que si se detalla es la composicion del pipeline de inferencia: seis grafos independientes, cada uno con su archivo de parametros y su archivo de pesos, mas un directorio `processor/` compartido que contiene el vocabulario, las reglas de merge, los tokens adicionales y el prompt negativo por defecto.

Los componentes proceden de modelos publicos: el transformer de preview y el refinador son de SandAI MAGI-2 Preview; el codificador de texto se basa en Qwen3.5-27B; el codificador de primer fotograma proviene de Wan2.2 TI2V 5B; y el decodificador de audio se convierte desde Stable Audio Open 1.0. La innovacion tecnica de esta publicacion no esta en el modelo sino en la conversion a ncnn y en el runtime Vulkan, que permite ejecutar el pipeline completo fuera del ecosistema PyTorch/CUDA. La model card no documenta tecnicas como decodificacion especulativa ni atención lineal.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con prompts en ingles.
- Generacion de video a partir de un prompt y un primer fotograma (image-to-video / first frame to video).
- Salida de audio estereo sincronizado con el video, gracias al decodificador derivado de Stable Audio Open 1.0.
- Dos resoluciones de preview (448×256 y 896×512) y refinado opcional hasta 1920×1080.
- Clips de 10 segundos de duracion.
- Ejecucion sobre Vulkan mediante ncnn, sin requerir CUDA.
- Verificacion de integridad mediante listas SHA256SUMS.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no documentadas; los prompts de ejemplo estan en ingles.

## Casos de uso

- Prototipado rapido de clips publicitarios: generar un clip de 10 segundos a 448×256 o 896×512 a partir de una descripcion textual para validar conceptos creativos antes de producir a 1080p con el refinador.
- Animacion de un fotograma existente: usar la modalidad first frame to video para dar movimiento a una ilustracion o fotografia fija, util en previsualizacion de storyboards.
- Generacion de video con audio integrado: producir clips con pista estereo sincronizada para demos musicales o pruebas de sonorizacion sin un pipeline de audio separado.
- Despliegue en estaciones de trabajo sin CUDA: al ejecutarse sobre Vulkan, permite correr el pipeline en equipos con GPU de distintos fabricantes usando el binario magi2-ncnn-vulkan.
- Pruebas de concepto en investigacion de video generativo: servir como referencia ejecutable de un pipeline de difusion de video con audio para experimentos de evaluacion cualitativa.
- Generacion de material de relleno en produccion audiovisual: crear planos cortos de recurso (B-roll) a partir de prompts concretos y refinarlos a 1080p cuando se necesite calidad final.
- Validacion de infraestructura de almacenamiento: el conjunto completo ocupa 272 GiB, por lo que sirve para probar flujos de descarga selectiva por subconjunto de archivos y verificacion con checksums.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (FVD, CLIP score u otras) ni datos de latencia o throughput.

## Requisitos de hardware

- Almacenamiento: el conjunto completo requiere 272,0 GiB; solo texto-a-video en preview necesita 259,3 GiB; first frame to video en preview, 259,5 GiB; texto-a-video a 1080p, 271,8 GiB.
- VRAM estimada para inferencia: no disponible. La model card no publica requisitos de memoria de vídeo.
- GPU recomendadas: no disponible. El runtime usa Vulkan, por lo que en principio es compatible con GPU de distintos fabricantes que implementen Vulkan, pero no se especifican modelos concretos ni minimos.
- Compatibilidad con GPU de consumo: no confirmada. Dado el tamano del pipeline (seis grafos, incluido un codificador de texto basado en un modelo de 27B), es previsible que exceda la VRAM de tarjetas de consumo habituales, pero no hay dato oficial.
- Opciones de despliegue: el binario magi2-ncnn-vulkan del repositorio github.com/nihui/magi2-ncnn-vulkan; descarga de pesos con la CLI de Hugging Face (`hf download`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Resolucion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| magi2-ncnn (esta ficha) | no disponible | clips de 10 s con audio | 448×256, 896×512, 1080p con refinador | Apache 2.0 + Stability AI Community License | ncnn / Vulkan |
| sand-ai/MAGI-2-preview (modelo base) | no disponible | clips de 10 s con audio | preview y refinador 1080p | no disponible en esta ficha | pesos originales (no ncnn) |
| Wan2.2 TI2V 5B (componente parcial) | 5B (solo el encoder de primer fotograma usado aqui) | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Huella de disco extrema: 272 GiB para el conjunto completo y mas de 259 GiB incluso para la modalidad de preview, lo que condiciona cualquier despliegue.
- Requisitos de VRAM no documentados: no hay garantia de que el pipeline quepa en GPU de consumo.
- Idiomas: los prompts de ejemplo y la interfaz se presentan en ingles; no se documenta soporte multilingue.
- Licencia mixta: el decodificador de audio esta sujeto a la Stability AI Community License, con posibles restricciones de uso comercial que deben revisarse en LICENSES/Stable-Audio-Open.md y Notice.txt antes de un uso en produccion.
- Procedencia: es una conversion de pesos de terceros, no un modelo entrenado por el autor del repositorio; la calidad final depende del modelo base de SandAI.
- Sin benchmarks publicados: no hay metricas objetivas de calidad de video o audio en la informacion disponible.
- Riesgo de alucinacion visual y de incoherencias temporales: inherente a los modelos de difusion de video; no se documentan evaluaciones al respecto.
- Popularidad y mantenimiento: 28 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- Fecha de creacion registrada en 2026-11-30, posterior a la mayoria de referencias del ecosistema; conviene verificar la vigencia de los enlaces y del binario asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nihui-szyl/magi2-ncnn
- Runtime ncnn Vulkan: https://github.com/nihui/magi2-ncnn-vulkan
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Codificador de texto (Qwen3.5-27B): https://huggingface.co/Qwen/Qwen3.5-27B
- Codificador de primer fotograma (Wan2.2 TI2V 5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Decodificador de audio (Stable Audio Open 1.0): https://huggingface.co/stabilityai/stable-audio-open-1.0
- Textos de licencia: https://huggingface.co/nihui-szyl/magi2-ncnn/tree/main/LICENSES
- Aviso de distribucion: https://huggingface.co/nihui-szyl/magi2-ncnn/blob/main/Notice.txt
