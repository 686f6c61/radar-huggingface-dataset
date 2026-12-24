# slm4apps/Terraville

## Resumen

Terraville es un modelo de generación de texto muy pequeno (5,86 M de parámetros) desarrollado por slm4apps, disenado para convertir peticiones en lenguaje natural sobre mundos, objetos, estilos y cambios en tiempo real en especificaciones JSON de vocabulario cerrado que un motor 3D puede construir al instante. Su rasgo diferencial es que se ejecuta íntegramente en el navegador con JavaScript plano y pesos int8 de 6,17 MiB, sin servidor, sin GPU y sin WebAssembly.

El modelo emplea una arquitectura transformer encoder-decoder (4 capas de encoder y 3 de decoder, dimensión 256, 4 cabezas) entrenada desde cero sobre 96.640 filas sintéticas. La salida se restringe a un vocabulario cerrado de 1.607 tokens (con hasta 30 por respuesta), lo que garantiza que el resultado siempre sea interpretable por el motor: si el usuario pide un objeto desconocido, devuelve el más cercano de la biblioteca de 1.461 nombres en lugar de rechazar la petición.

Es relevante ahora porque demuestra un patrón alternativo a los LLM de gran tamano para tareas de interfaz: en lugar de generar lenguaje libre y parsearlo, el modelo emite tokens cerrados validables, con una latencia mediana de 191 ms por petición en una sola hebra de CPU. La combinación de licencia Apache-2.0, tamaano reducido y ejecución en cliente lo hace utilizable en demos y prototipos de mundo abierto procedural sin infraestructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder, pre-LayerNorm, GELU, posiciones aprendidas, embedding de salida con pesos compartidos |
| Parámetros totales | 5,86 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada: hasta 112 caracteres en minúsculas (45 símbolos); salida: hasta 30 tokens de vocabulario cerrado |
| Tipos de cuantizacion | int8 por tensor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propio (terraville-tiny.bin, 6.471.680 bytes / 6,17 MiB) más manifiesto JSON (41.962 bytes); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

Terraville es un transformer encoder-decoder compacto con pre-LayerNorm, activaciones GELU, posiciones aprendidas y pesos compartidos entre el embedding de salida y la proyección final. La configuración es d=256, 4 cabezas de atención, FFN de 768, 4 capas de encoder y 3 de decoder. La entrada se tokeniza a nivel de carácter en minúsculas (45 símbolos, hasta 112 caracteres) y la salida es un vocabulario cerrado de 1.607 tokens con un máximo de 30 tokens por respuesta.

El entrenamiento se realizó desde cero (sin modelo base) durante 8 épocas con AdamW, learning rate 1,5e-3 y batch de 256, en 2.301 segundos sobre un portátil Apple Silicon (MPS). Los datos son totalmente sintéticos, generados por `tools/gen_tiny.py`: 96.640 filas de entrenamiento (objetos 38.040, mundos 33.716, cambios en vivo 9.000, herramientas 6.758, parches 4.519, chat 4.607) y 660 filas de validación. Las plantillas se cruzan con vocabulario de biomas, terreno, agua, hora, plantas y características, además de 67 verbos de objeto. Se retuvieron deliberadamente para pruebas plantillas de frases completas, 3 verbos y un conjunto de sinónimos nunca vistos. No se indica uso de RLHF ni DPO. La inferencia en producción es decodificación greedy en JavaScript plano (`src/tinylm.js`), con paridad de tokens verificada frente a la referencia en PyTorch.

## Capacidades

- Generación de especificaciones de mundo en vocabulario cerrado: bioma, terreno, agua, hora, plantas con densidad y características con conteos.
- Generación de objetos a partir de peticiones de item: uno de los 1.461 nombres de la biblioteca con color, cantidad y estilo; las peticiones desconocidas se resuelven al objeto más cercano ("Closest I have: X").
- Selección de estilo entre 14 opciones (voxel, toy brick, neon city, cartoon, low poly, realistic, entre otros).
- Cambios en vivo parametrizados: aspecto (dificultad, velocidad, salud, daño, aparición, chatarra, oleada) más dirección.
- Generación de herramientas: herramienta + tamano (por ejemplo, excavar un agujero grande).
- Chat acotado: 12 respuestas fijas ante preguntas como "¿qué puedes hacer?".
- Robustez a variaciones léxicas: verbos intercambiables (add / make / spawn / place / get me a) y tolerancia a errores tipográficos.
- Operación multilingüe: solo inglés.

## Casos de uso

- Demos interactivas en navegador: el modelo carga con la página (6,17 MiB int8) y responde en JavaScript plano con p50 de 191 ms, lo que permite prototipos de mundo abierto sin backend ni GPU.
- Editores de escenas 3D en cliente: integrar el modelo en una herramienta basada en three.js para que el usuario construya escenas mediante instrucciones, validando la salida con el validador de vocabulario cerrado antes de aplicarla.
- Sistemas de juego procedural: el runtime de packs (`packs/*.json`) interpreta los tokens cerrados emitidos por el modelo para aplicar reglas de juego (dificultad, aparición, oleadas) sin que el modelo escriba lógica.
- Interfaces de configuración rápida: generar parámetros de mundo (bioma, agua, hora, densidad de plantas) a partir de frases como "a snowy island at night with a lighthouse", reduciendo formularios a una única entrada de texto.
- Modos de juego con peticiones de objetos: en modos de búsqueda del tesoro o supervivencia, el usuario nombra un objeto y el modelo lo resuelve a la biblioteca (el autor reporta 10/10 en su modo de scavenger hunt).
- Sistemas de edición en vivo de partidas: cambiar dificultad, velocidad o recursos con comandos en lenguaje natural durante la partida, con cambios mapeados a aspectos concretos.
- Prototipado de investigacion en modelos diminutos: servir como línea base reproducible de un transformer encoder-decoder entrenado desde cero con datos sintéticos y evaluación de vocabulario cerrado.

## Benchmarks y rendimiento

Evaluación con el motor JavaScript plano sobre los pesos int8 (el código real de la página), en una hebra de CPU. "Exact" = especificación completa correcta; "field" = proporción de campos correctos; "valid" = pasa el validador de vocabulario cerrado.

| Split de prueba | n | Exact % | Field % | Valid % | Reglas por palabras clave exact % |
|---|---:|---:|---:|---:|---:|
| Frases vistas en entrenamiento | 437 | 94,5 | 97,9 | 100 | 24,7 |
| Frases nunca vistas | 300 | 91,0 | 97,8 | 100 | 56,0 |
| Sinónimos nunca vistos | 360 | 23,6 | 70,9 | 99,2 | 39,2 |
| Todos | 1.097 (parcial) | no disponible | no disponible | no disponible | no disponible |

El dato de la fila "todos" aparece truncado en la información disponible. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0; la inferencia usa pesos int8 de 6,17 MiB (5,81 MiB gzip) y se ejecuta en CPU.
- GPU recomendadas: ninguna; corre en cualquier navegador con JavaScript, sin WebAssembly ni GPU.
- Compatibilidad con GPU de consumo: el modelo no necesita GPU de ningún tipo; funciona en portátiles y dispositivos con CPU de un solo hilo.
- Opciones de despliegue: motor JavaScript propio (`src/tinylm.js`) y manifiesto `terraville-tiny.json` más binario int8; demo en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (los formatos GGUF y safetensors no están disponibles).
- Latencia y throughput: p50 de 191 ms por petición en una hebra de CPU; throughput no disponible.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de generación de mundos o comandos con vocabulario cerrado y ejecución en navegador. La alternativa citada por el propio autor es su modelo hermano Maris3D para Blender, de distinta tarea.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terraville | 5,86 M | 112 caracteres de entrada / 30 tokens de salida | Texto a especificación de mundo en vocabulario cerrado, en navegador | Apache-2.0 | Hugging Face, GitHub y demo en Space |
| Maris3D | no disponible | no disponible | Generación de diseños para Blender | Apache-2.0 | Hugging Face |
| Alternativas generalistas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El alcance funcional está muy acotado: solo emite especificaciones de vocabulario cerrado (mundos, objetos, estilos, cambios, herramientas y chat de 12 respuestas fijas); no es un generador de texto general.
- El rendimiento cae con sinónimos nunca vistos: 23,6 % exacto frente a 91,0 % con frases nuevas construidas con el vocabulario de entrenamiento; conviene ampliar el vocabulario o la cobertura de sinónimos antes de producción.
- Solo admite inglés y entrada en minúsculas de hasta 112 caracteres.
- Riesgo de interpretación errónea de peticiones ambiguas: el diseño sustituye el rechazo por el objeto más cercano de la biblioteca, lo que puede producir sustituciones no deseadas si no se avisa al usuario.
- La salida bruta nunca debe confiarse sin validar: el propio autor recomienda pasar siempre por el validador (`validate`) porque el modelo no escribe lógica.
- La biblioteca de objetos procede parcialmente de diseños redactados por modelos de lenguaje grandes y revisados por scripts del proyecto; la calidad de esos datos depende de ese filtrado.
- La información de evaluación está parcialmente truncada (fila "todos" del conjunto de prueba), por lo que no hay cifra global agregada disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y avisos; no se han documentado restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slm4apps/Terraville
- Demo en Spaces: https://huggingface.co/spaces/slm4apps/Terraville
- Código en GitHub: https://github.com/slm4apps/terraville
- Maris3D for Blender: https://huggingface.co/slm4apps/Maris3D-Blender
- Receta de entrenamiento: TRAINING.md (en el repositorio de GitHub)
- Evaluación completa: sección "Evaluation" de la model card en Hugging Face
