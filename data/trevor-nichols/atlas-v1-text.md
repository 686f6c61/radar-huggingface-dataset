# trevor-nichols/atlas-v1-text

## Resumen

Atlas v1 Text es un modelo de difusion de tipo diffusion transformer disenado especificamente para generar sprites de pixel art de 16x16 pixeles con canal alfa nativo (RGBA) a partir de descripciones cortas en ingles. Lo desarrolla el usuario trevor-nichols, con arquitectura y entrenamiento propios sobre el dataset publico Pixel Art Atlas de Angais, y se publica bajo licencia Apache 2.0.

El modelo tiene 316 millones de parametros en el generador, 24 bloques, anchura 768 y 12 cabezas de atencion. Aprende velocidad de rectified flow sobre parches 2x2 de pixeles RGBA de 16x16 y predice la transparencia de forma directa, sin postprocesado de mascara. Se entreno durante 200.000 pasos con batch 64 y un 10% de caption dropout, cubriendo los 1.127.509 sprites elegibles del dataset en 12,8 millones de muestreos.

Su relevancia actual radica en que cubre un nicho muy concreto del pipeline de videojuegos indie: la generacion rapida de assets de pixel art con fondo transparente listo para usar, algo que los modelos texto-a-imagen generalistas no resuelven bien porque no producen alfa nativo ni respetan la rejilla de 16x16. Es un checkpoint ligero (1,3 GB en el repositorio, pesos en FP32 Safetensors) que se puede ejecutar en local con CPU, Apple Silicon MPS o CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de flujo unico (single-stream), rectified flow sobre parches 2x2 de 16x16 RGBA |
| Parametros totales | 316.339.696 (generador); 316.340.080 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje; la entrada es un prompt corto en ingles) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 Safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (excluye dataset de entrenamiento y materiales de terceros) |
| Formato de pesos | Safetensors (FP32), con configuracion y checksums SHA-256 |

## Arquitectura y entrenamiento

El generador es un diffusion transformer de flujo unico con 24 bloques, anchura 768 y 12 cabezas de atencion. Aprende la velocidad de rectified flow sobre parches de 2x2 pixeles de una imagen RGBA de 16x16, y predice el canal alfa directamente en lugar de generar una mascara aparte. El codificador de texto es Voyage 4 Nano de MongoDB, que se mantiene congelado y se carga como dependencia separada y fijada por version. El repositorio contiene solo los pesos de inferencia del generador en FP32 Safetensors, junto con la configuracion y los checksums SHA-256.

El entrenamiento se hizo desde cero sobre el dataset Pixel Art Atlas de Angais (1,4 millones de sprites). Los primeros 200.000 pasos usaron batch de 64 y un 10% de caption dropout; en 12,8 millones de muestreos aparecieron los 1.127.509 sprites elegibles con sus captions originales. Este checkpoint uso solo objetivos de sprite y captions originales, con una rama incondicional. Para una continuacion multimodal separada se curaron 1.050.109 pares elegibles con imagenes de referencia sinteticas, que entraron en entrenamiento despues de este checkpoint. La inferencia por defecto usa 30 pasos Euler y guidance 3 para adherencia al prompt o 2 para mayor variacion.

## Capacidades

- Generacion de sprites de pixel art de 16x16 pixeles con transparencia RGBA nativa a partir de prompts cortos en ingles.
- Prediccion directa del canal alfa, sin postprocesado de mascara.
- Generacion de multiples variaciones por prompt cambiando la semilla (cada variacion avanza la semilla en uno).
- Control de adherencia al prompt mediante guidance (3 para adherencia, 2 para variacion).
- Generacion de sujetos de personaje, inventario, comida y exteriores (segun los ejemplos de la galeria).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion texto-a-imagen, no un modelo de lenguaje.
- Capacidades multilingues: solo ingles.
- La via de imagen (referencia visual) esta inactiva en este checkpoint; para referencias visuales el autor remite a Atlas v1 Multimodal.

## Casos de uso

- Generacion rapida de assets para prototipos de videojuegos indie: un desarrollador puede escribir "A little baby dragon" y obtener cuatro variantes de 16x16 con fondo transparente en 30 pasos, listas para importar en un motor como Godot o Unity sin recortar fondos.
- Creacion de iconos de inventario: el modelo genera objetos pequenos (comida, armas, pociones) con alfa nativo, adecuados para rejillas de inventario de 16x16 en RPGs.
- Generacion de sprites de personajes para pruebas de concepto: util para validar direccion de arte de un juego antes de encargar arte final, con la posibilidad de generar 8 semillas por prompt para explorar variaciones.
- Relleno de huecos en atlas de sprites: cuando falta un sprite concreto de una categoria, se puede generar con un prompt descriptivo y revisarlo antes de integrarlo en el atlas.
- Herramientas de creacion asistida para artistas: un plugin o interfaz local (como el Sprite Studio del autor) que permita a artistas de pixel art generar borradores sobre los que iterar manualmente.
- Generacion de sprites para prototipos de juegos moviles o web: el modelo cabe en CPU o Apple Silicon MPS, por lo que se puede ejecutar en un portatil durante el desarrollo sin depender de servicios en la nube.
- Automatizacion de contenido para mods o juegos de comunidad: generar variantes de sprites existentes a partir de descripciones para packs de mods, revisando siempre el resultado por posibles parecidos con disenos existentes.

## Benchmarks y rendimiento

Evaluacion protegida publicada por el autor (muestreo unico por caso, 30 pasos, guidance 3 para texto):

| Entrada | Casos | Closest of 20 | Mask IoU | Reconocible en revision enmascarada |
|---|---:|---:|---:|---:|
| Texto | 4.604 | 77,3% | 0,799 | 81/100 |

Notas de la evaluacion: la metrica "closest of 20" clasifica el sprite original entre 20 sprites de la misma categoria usando color y forma, y puede fallar con representaciones alternativas validas. Mask IoU mide el solapamiento de silueta con alfa 128. La fraccion de reconocimiento la juzgo un revisor de IA sobre una muestra estratificada mas pequena con etiquetas ocultas. En el subconjunto original de familias no vistas del panel enmascarado, 13/24 fueron reconocibles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un generador de 316 millones de parametros en FP32 (aproximadamente 1,3 GB de pesos), la inferencia cabe en menos de 4 GB de VRAM en GPU, y en CPU o Apple Silicon MPS sin GPU dedicada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien funciona en CPU y en Apple Silicon via MPS, segun la guia de instalacion del autor.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: paquete Python `atlas_sprites` (repositorio GitHub del autor), con soporte para CPU, Apple Silicon MPS, CUDA y uso offline. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor indica que los pixeles pueden diferir entre dispositivos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo compite en la categoria de generacion de pixel art con transparencia, donde los modelos texto-a-imagen generalistas (Stable Diffusion, FLUX, etc.) no producen alfa nativo ni rejilla de 16x16, pero no se aportan datos comparativos en la documentacion del autor. El propio autor remite a Atlas v1 Multimodal para el caso de uso con referencia visual, que es un modelo hermano de la misma familia y no un competidor externo.

## Limitaciones y advertencias

- Los sujetos compuestos pueden fusionarse en un solo objeto y los puntos de vista, detalles pequenos y texto pueden ser poco fiables.
- El modelo solo entiende prompts en ingles; no hay soporte multilingue.
- La via de imagen (referencia visual) esta inactiva en este checkpoint; para referencias visuales hay que usar Atlas v1 Multimodal.
- La evaluacion de reconocimiento se hizo sobre una muestra pequena con un revisor de IA, no con evaluacion humana a gran escala; en familias no vistas solo 13/24 fueron reconocibles.
- Riesgo de parecido con disenos existentes: el autor recomienda revisar el arte generado antes de usarlo, incluida la posible semejanza con disenos ya existentes.
- La licencia Apache 2.0 cubre los pesos y la configuracion del generador, pero excluye el dataset de entrenamiento y los materiales de terceros; el codificador Voyage 4 Nano se descarga aparte y mantiene su propia licencia, que debe conservarse en cualquier redistribucion.
- El dataset original tiene dedicacion CC0, pero solo cubre los derechos que Angais puede ceder; el codificador y otras dependencias mantienen sus propios terminos.
- Los pixeles generados pueden diferir entre dispositivos (CPU, MPS, CUDA), lo que afecta a la reproducibilidad exacta.
- Es un modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/trevor-nichols/atlas-v1-text
- Modelo multimodal hermano: https://huggingface.co/trevor-nichols/atlas-v1-multimodal
- Demo (Sprite Studio): https://huggingface.co/spaces/trevor-nichols/atlas-sprite-studio
- Codigo de inferencia: https://github.com/trevor-nichols/atlas-sprites
- Galeria: https://github.com/trevor-nichols/atlas-sprites/tree/main/showcase
- Evaluacion: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/benchmarks.md
- Arquitectura: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/architecture.md
- Entrenamiento y datos: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/training.md
- Instalacion: https://github.com/trevor-nichols/atlas-sprites/blob/main/docs/installation.md
- Creditos y terminos de terceros: https://github.com/trevor-nichols/atlas-sprites/blob/main/THIRD_PARTY.md
- Dataset: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Codificador de texto: https://huggingface.co/MongoDB/voyage-4-nano
- Licencia: https://huggingface.co/trevor-nichols/atlas-v1-text/blob/main/LICENSE
