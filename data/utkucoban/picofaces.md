# utkucoban/PicoFaces

## Resumen

PicoFaces es una familia de generadores de caras sinteticas de tamano extremadamente reducido, desarrollada por el usuario utkucoban y publicada en Hugging Face con licencia Apache-2.0. El objetivo del proyecto es demostrar que es posible generar retratos de personas inexistentes con modelos de apenas unos kilobytes, ejecutables directamente en el navegador mediante WebGPU. Los tres modelos de la familia son PicoFaces v1 (9,5 KB, 64x64), PicoFaces v2 (100 KB, 128x128) y PicoFaces v2-L (1 MB, 128x128).

La relevancia del proyecto es fundamentalmente experimental y de investigacion: se encuentra en la interseccion de la generacion incondicional de imagenes, la cuantizacion agresiva, las redes de automatas celulares neuronales y los navegadores como plataformas de inferencia. Frente a los modelos de difusion de cientos de millones de parametros, PicoFaces propone una alternativa de despliegue edge de huella practicamente nula.

No es un modelo de lenguaje: no procesa texto ni idiomas, y su pipeline es `unconditional-image-generation`. Por tanto, los apartados de capacidades linguisticas o tool calling no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | v1: automata celular neuronal (NCA) + eigenfaces; v2 y v2-L: StyleGAN compacto cuantizado |
| Parametros totales | v1: 9.040 parametros int8 (red 57 -> 80 -> 15); v2 y v2-L: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | int8 (v1); cuantizado en precision no especificada (v2 y v2-L) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios propietarios (`.bin`): `picofaces.bin`, `picofaces-v2.bin`, `picofaces-v2-L.bin` |

Tamano de los ficheros de pesos:

| Modelo | Fichero | Tamano | Resolucion | Arquitectura |
|---|---|---|---|---|
| PicoFaces v1 | `picofaces.bin` | 9.551 bytes | 64x64 | Automata celular neuronal + eigenfaces |
| PicoFaces v2 | `picofaces-v2.bin` | 99.642 bytes | 128x128 | StyleGAN compacto cuantizado |
| PicoFaces v2-L | `picofaces-v2-L.bin` | 994.466 bytes | 128x128 | StyleGAN compacto cuantizado de mayor tamano |

## Arquitectura y entrenamiento

PicoFaces v1 sigue un proceso de dos etapas. Primero, un codigo aleatorio de 32 numeros mezcla 32 eigenfaces para producir un boceto de cara en 8x8; cada eigenface es simetrico o antisimetrico respecto al eje de simetria, por lo que solo se almacena su mitad izquierda. Segundo, un automata celular neuronal hace crecer el boceto hasta 64x64 atravesando cuatro escalas (8 -> 16 -> 32 -> 64) con una unica red 57 -> 80 -> 15, que suma 9.040 parametros almacenados en int8.

Los modelos pertenecen a la familia de generacion incondicional de imagenes: las secciones de la model card relativas a especificaciones de entrenamiento (numero de tokens), composicion detallada del dataset o refuerzo de estilo de NLP no existen en este artefacto por su naturaleza. En su lugar, el autor indica que los tres modelos se entrenaron con retratos FFHQ curados de frente, filtrados por pose de cabeza, gafas, caras cubiertas, caras adicionales y ninos pequenos, y con fondos desenfocados. Estan disponibles los rangos de mezcla del generador de semillas (`python picofaces.py 16 0` genera 16 caras con semilla 0). No se han documentado metodos de `RLHF` ni `DPO` (no aplican) ni resultados de calidad(FID) en la informacion disponible.

El codigo de entrenamiento de PicoFaces v1 esta publicado en la carpeta `Training/` del repositorio; el de v2 y v2-L iba a liberarse conforme a la nota del autor, aunque no consta fecha definitiva en la informacion proporcionada.

## Capacidades

- Generacion incondicional de caras sinteticas de personas que no existen, sin condicionamiento por texto ni por imagen; la generacion se controla unicamente por semilla o codigo latente.
- Tres niveles de fidelidad y coste: 64x64 (v1), 128x128 (v2) y 128x128 con mayor tamano (v2-L).
- Inferencia en navegador mediante WebGPU, orientada a demos y uso en cliente sin backend.
- Automata celular neuronal para "hacer crecer" la imagen por escalas (8 -> 16 -> 32 -> 64), un mecanismo distinto de la generacion iterativa de los modelos de difusion.
- Modelo v1 completamente reconstruible a partir de eigenfaces y un codigo latente de 32 numeros, lo que permite generacion practicamente determinista.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision de entrada, audio ni ninguna capacidad de lenguaje natural: no procede en este tipo de modelo.

## Casos de uso

- Demo interactiva en navegador: la inferencia con WebGPU y pesos de 9,5 KB a 1 MB permite generar caras directamente en la pestana del navegador sin backend ni descarga de modelos pesados, ideal para portfolios, charlas y posts tecnicos.
- Prototipado de avatares sin datos personales: al generar siempre caras ficticias a partir de un codigo latente, puede usarse para poblar interfaces de pruebas con imagenes que no corresponden a personas reales.
- Datos sinteticos para pruebas de pipelines de vision por computador: personas que no existen pueden servir como material de test de detectores de cara, clasificadores de genero o experimentos de privacidad.
- Educacion en generacion de imagenes: la arquitectura v1 es inspeccionable (eigenfaces + red 57 -> 80 -> 15) y sirve para explicar en aula conceptos de latentes, automatas celulares neuronales y cuantizacion int8.
- Investigacion en modelos extremadamente pequenos: la familia sirve como linea base para estudios de compresion, generacion en edge y comparativas de coste/calidad.
- Integracion en entornos muy restringidos: el fichero de 9,5 KB cabe en firmware, dispositivos IoT o entornos con cuotas estrictas de almacenamiento, donde otros modelos de generacion son inviables.
- Generacion de datasets para experimentos de anonimizacion o privacidad por diseno: los modelos estan entrenados en FFHQ curado y producen identidades inexistentes, lo que evita exponer caras reales en demostraciones publicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula. Con 9,5 KB (v1), 100 KB (v2) y 1 MB (v2-L) los pesos caben en cualquier cache o memoria compartida, incluso en navegador.
- GPU recomendadas: no se requiere GPU dedicada; WebGPU funciona en GPU integradas y en moviles compatibles. Para escritorio, cualquier GPU con soporte WebGPU es suficiente.
- Cabe en consumer GPU y tambien en Cliente sin GPU: la variante v1 esta pensada explicitamente para ejecutarse en el navegador; el cuello de botella, si lo hay, es la activacion de WebGPU, no la memoria.
- Opciones de despliegue: inferencia en navegador con WebGPU (Space `utkucoban/PicoFaces`), script Python del propio repositorio (`picofaces.py`) y, para v1, los ficheros de entrenamiento en `Training/`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; no aplican o no estan documentados.
- Latencia y throughput estimados: no disponibles. Al usar NCA con crecimiento por escalas y StyleGAN compacto cuantizado, cabe esperar tiempos de decenas de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoFaces v1 | NCA + eigenfaces, incondicional | 9.040 int8 | 64x64 | Apache-2.0 | Repo HF y Space |
| PicoFaces v2 / v2-L | StyleGAN compacto cuantizado | No disponible | 128x128 | Apache-2.0 | Repo HF y Space |
| StyleGAN2 / StyleGAN3 clasicos | GAN de caras | Decenas de millones (no disponible en esta fuente) | 1024x1024 (tipico) | Distintas segun repositorio (no disponible) | No disponible |
| Modelos de difusion de caras (p.ej. variantes de Latent Diffusion) | Difusion | Cientos de millones (no disponible en esta fuente) | 512-1024 (tipico) | Variadas | No disponible |

La comparativa se limita a señalar la diferencia de orden de magnitud en parametros y resolucion; no se dispone de datos numericos de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset procede de FFHQ curado y filtrado; la distribucion demografica y de estilo fotografico del modelo hereda la del dataset de origen. No se documentan analisis de sesgo.
- Riesgo de alucinacion: en generacion de imagenes el riesgo equivalente es la produccion de artefactos faciales (asimetrias, ojos anormales, texturas irreales), especialmente con 9,5 KB de pesos y resolucion 64x64; no se han publicado metricas de calidad (FID, etc.).
- Limitaciones de contexto o idioma: el modelo no procesa texto ni idiomas; no admite prompts. El unico control es el codigo latente o la semilla.
- Restricciones de licencia: la licencia Apache-2.0 permite uso comercial y modificacion, pero hay que respetar la atribucion y el aviso de licencia; el training set FFHQ tiene su propia licencia que conviene revisar antes de reentrenar.
- Caveats para produccion: el proyecto tiene 0 descargas en el momento de la consulta, la documentacion esta incompleta (falta liberacion de codigo de entrenamiento de v2 y v2-L y faltan metricas), y el despliegue depende de WebGPU, no disponible en todos los navegadores o dispositivos. Para produccion seria recomendable validar calidad y sesgos antes de usarlo.
- Separacion por edad: la model card indica filtrado de ninos pequenos en los datos; el autor deja claro el uso de caras de personas inexistentes, pero la responsabilidad de uso queda del lado del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/utkucoban/PicoFaces
- Space de demo: https://huggingface.co/spaces/utkucoban/PicoFaces
- Ficheros de pesos: `picofaces.bin`, `picofaces-v2.bin`, `picofaces-v2-L.bin` en el repositorio
- Script Python de inferencia y generacion: `picofaces.py`
- Codigo de entrenamiento de v1: carpeta `Training/`
- Dataset de origen (FFHQ): https://github.com/NVlabs/ffhq-dataset
