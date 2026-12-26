# yousa0624/qingka-food-vision-2b-gguf

## Resumen

QingKa-Food-Vision-2B es un modelo de vision-lenguaje de 2 000 millones de parametros derivado de `unsloth/Qwen3.5-2B`, especializado en reconocimiento visual de cocina china y estimacion nutricional. Lo publica el usuario yousa0624 como pesos GGUF listos para inference offline con llama.cpp, pensados para el modo local de la aplicacion QingKa (轻卡), una app de seguimiento nutricional orientada al mercado chino.

La pieza central es un LoRA de rango 16 que modifica tanto la torre de vision (96 modulos) como las capas de lenguaje (186 modulos), fusionado sobre el modelo base y reexportado con llama.cpp como un unico fichero `Q4_K_M` (5,4 bits por peso) mas un proyector visual `mmproj` en F16. El modelo recibe una fotografia de un plato y devuelve un JSON estricto con los nombres de los platos, la estimacion de calorias y gramos, una nota de registro y una evaluacion de la calidad de la imagen.

Su relevancia practica es acotada pero clara: demuestra un flujo completo (LoRA multimodal, fusion, conversion a GGUF, cuantizacion y validacion con hash) ejecutable en CPU y en hardware de consumo, con mejoras medibles frente al modelo base en un conjunto de validacion muy pequeno (32 imagenes). Esta disponible bajo licencia Apache-2.0 y solo soporta chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + capas de lenguaje) heredada de Qwen3.5-2B, con LoRA fusionado |
| Parametros totales | 2 000 millones (2B), segun el modelo base |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4 096 tokens (valor usado en el ejemplo de inferencia; no se especifica el maximo del modelo) |
| Tipos de cuantizacion | `Q4_K_M` en el modelo principal (5,4 BPW tras partir de 16,0 BPW); `F16` en el proyector visual |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el LoRA original esta en safetensors |

Ficheros publicados:

| Fichero | Tamano | SHA-256 |
|---|---:|---|
| `QingKa-Food-Vision-2B-Q4_K_M.gguf` | 1 322 981 760 B | `99f480ef36a36eeecc6a3ead514debb7c89d46caf35b1c714d5eaf4a3e936a91` |
| `QingKa-Food-Vision-2B-mmproj-F16.gguf` | 668 226 592 B | `005b1ab556993e8dfaf4cf9e620176c026ca07562d4e73bd4c7c03c8e31182e9` |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B` (revision `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7`) y se adapta con un LoRA de rango 16 y alpha 16 (`yousa0624/qingka-food-vision-2b-lora`). El adaptador cubre 282 modulos: 186 de las capas de lenguaje y 96 de la torre de vision. La fusion se realiza sobre los pesos originales con la formula `W' = W + (B @ A) * alpha / r`, calculada en fp32 y devuelta al dtype original, generando un unico `model.safetensors`. Despues se convierte con `convert_hf_to_gguf.py --outtype bf16` (3 897 385 728 B el modelo principal y 668 226 592 B el `mmproj` `--outtype f16`) y se cuantiza con `llama-quantize ... Q4_K_M` sobre el commit `0376b39f91ade6d482b3a863771cb18114c6fa9e` de llama.cpp. No se utilizo imatrix ni las recetas dinamicas de Unsloth.

El motivo de publicar un modelo fusionado en lugar de un LoRA GGUF es tecnico: el LoRA altera la torre de vision y la capa de adaptadores de llama.cpp solo puede superponerse al modelo de texto, por lo que la modificacion visual no seria aplicable sobre el `UD-Q4_K_XL` y `mmproj-F16` del base. En cuanto a datos, las etiquetas provienen de un VLM docente, con anotaciones generadas automaticamente («silver labels»), y las imagenes de entrenamiento vienen de ChineseFoodNet, un conjunto orientado a investigacion academica. El modelo se entrena con el prompt de sistema de la app QingKa y en modo no-thinking (`enable_thinking: false`), por lo que la salida esperada es JSON desnudo con las claves `dishes`, `note` y `image_quality`. No se detalla el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento visual de platos de cocina china a partir de una sola fotografia.
- Estimacion de nombres de platos, peso en gramos y calorias por plato.
- Generacion de un registro resumido en una frase y evaluacion de la calidad de la imagen.
- Salida estructurada en JSON estricto (100 % de acierto en el conjunto de validacion de 32 imagenes frente al 93,8 % del base).
- Inferencia multimodal de extremo a extremo offline con llama.cpp (`llama-mtmd-cli`).
- Modo no-thinking por diseno: el modelo no esta entrenado para emitir razonamiento previo.
- No consta soporte de tool calling, function calling ni capacidades de agente.
- Multilingue: unicamente chino.

## Casos de uso

- Registro dietetico por fotografia en la app QingKa: la app pasa la foto de un plato al modelo junto con sus prompts de sistema y usuario, y este devuelve el JSON que la interfaz inserta directamente en el diario del usuario. La ventana de 4 096 tokens del ejemplo de inferencia cubre con holgura el prompt y la respuesta.
- Modo offline en dispositivos: los pesos `Q4_K_M` de 1,32 GB mas el `mmproj` de 668 MB permiten ejecutar el modelo en CPU con llama.cpp sin conectividad, lo que encaja con el flujo de descarga con verificacion SHA-256 descrito por el autor.
- Seguimiento de la calidad de la imagen: la clave `image_quality` del JSON permite a la cliente solicitar una nueva foto cuando la actual no es apta, sin necesidad de un segundo modelo.
- Prototipos de nutricion comunitaria: el modelo puede servir para estimar de forma aproximada el aporte calorico de menus chinos en estudios piloto o herramientas internas, siempre que se acepte la naturaleza orientativa de las cifras.
- Validacion de pipeline omnicanal: con el prompt de la app, los desarrolladores pueden construir pruebas de humo deterministas (`--temp 0 --seed 3407`) para comprobar la integridad de un despliegue llama.cpp antes de liberar a produccion.
- Base para ajustes futuros: al ser un derivado bajo Apache-2.0 con pesos y adaptador identificados por revision y hash, sirve como punto de partida reproducible para nuevos LoRA especializados en cocina o para reentrenar con etiquetas revisadas manualmente.

## Benchmarks y rendimiento

Metricas publicadas por el autor en un conjunto de validacion de 32 imagenes (decodificacion voraz, FP32 del modelo ajustado frente al base):

| Metrica (32 imagenes) | Base | Vision ajustada |
|---|---:|---:|
| JSON estricto | 93,8 % | 100 % |
| Conjunto de nombres de plato identico | 20,0 % (6/32) | 56,3 % (18/32) |
| Coincidencia por plato | 20,0 % (6/35) | 58,9 % (20/35) |
| MAPE de calorias (solo platos con nombre coincidente) | 32,2 % (n=6) | 16,5 % (n=20) |
| Error calorico <= 20 % | 33,3 % | 70,0 % |
| MAE en gramos | 106,7 g | 52,8 g |

Prueba de humo con `Q4_K_M` en CPU mediante `llama-mtmd-cli` sobre 6 imagenes de validacion: 6/6 terminan correctamente y devuelven JSON estricto, con una coincidencia de nombres del 58,3 % y un MAPE calorico del 14,7 % (referencia FP32 sobre las mismas imagenes: 80,6 % y 5,9 %). Dos ejecuciones independientes de cuantizacion produjeron ficheros con tamano y SHA-256 identicos.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,33 GB para el `Q4_K_M` mas 0,67 GB del `mmproj` F16, es decir, unos 2,0 GB de peso total; en la practica es necesario anadir buffer KV y de imagen, por lo que conviene contar con 3-4 GB.
- Inferencia en CPU viable: el autor documenta ejecucion con llama.cpp en CPU, lo que reduce el umbral a un equipo sin GPU dedicada.
- GPU recomendadas: no disponible de forma especifica; por tamano de pesos, cualquier GPU con 4 GB o mas de VRAM es susceptible de alojarlo, y el base de 2B se ejecuta tambien en tarjetas consumer anteriores.
- Cabida en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 o superiores; en tarjetas con menos de 4 GB habria que recurrir a CPU o a offload parcial.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` para multimodal, `llama-server` para servicio), basada en el formato GGUF. Ollama, vLLM y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponible; solo se describe latencia de ejecucion en CPU sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| QingKa-Food-Vision-2B (este) | 2B | 4 096 (ejemplo de uso) | Si | Chino | Apache-2.0 | LoRA multimodal fusionado para comida china; salida JSON |
| `unsloth/Qwen3.5-2B` | 2B | No disponible | Si | Multilingue (base) | Apache-2.0 (heredada) | Base sin ajuste; peor rendimiento en identificacion de platos (20 % en el set de 32 imagenes) |
| `yousa0624/qingka-food-vision-2b-lora` | LoRA sobre 2B | Depende del base | Si | Chino | Apache-2.0 | Mismo ajuste en formato adaptador safetensors, previo a la fusion y cuantizacion |
| Otras alternativas de VLM ligero para nutricion | No disponible | No disponible | Si | No disponible | No disponible | No se han identificado comparables en la informacion proporcionada |

No hay datos de benchmarks publicos (MMLU, HumanEval, GSM8K) para este modelo, por lo que la comparativa se limita al set interno de validacion creado por el autor.

## Limitaciones y advertencias

- El conjunto de validacion tiene solo 32 imagenes y las etiquetas son generadas por un VLM docente, con ruido y criterios inconsistentes; las metricas deben leerse como indicativas, no definitivas.
- Debilidad en escenarios de varios platos por imagen y en el reconocimiento de guarniciones.
- La identificacion de platos nunca vistos depende del conocimiento general heredado del modelo base, y la estimacion calorica es solo orientativa.
- La cuantizacion `Q4_K_M` y el preprocesado de imagen de llama.cpp, distinto del usado en evaluacion, introducen error adicional: en la prueba de humo de 6 imagenes, 4 coinciden en nombres de plato con la referencia FP32 (58,3 % frente a 80,6 %).
- El modelo esta entrenado en modo no-thinking y con el prompt de sistema de QingKa; usar la plantilla de chat por defecto de llama.cpp provoca que emita razonamiento antes del JSON y rompe el contrato de salida. Habra que forzar `--jinja --chat-template` con una copia de la plantilla sin pensamiento o usar la app, que ya envia `enableThinking: false`.
- Riesgo de alucinacion en nombres de platos y en cifras nutricionales cuando la imagen es ambigua o de baja calidad; conviene validar la clave `image_quality` antes de consumir el resultado.
- Restricciones de datos: las imagenes de entrenamiento provienen de ChineseFoodNet, destinada a investigacion academica, y las etiquetas tienen sus propias condiciones; el repositorio no incluye imagenes, pero cualquier uso o redistribucion debe verificar las licencias de origen.
- La licencia del codigo y los pesos es Apache-2.0 (heredada de Qwen3.5), pero eso no libera las obligaciones sobre datos de entrenamiento y etiquetas.
- Solo soporta chino; no se debe asumir historial multilingue en prompts ni en respuestas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yousa0624/qingka-food-vision-2b-gguf
- LoRA de origen: https://huggingface.co/yousa0624/qingka-food-vision-2b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Registro de tools/food_lora: https://github.com/Yousaling0624/qingka/blob/main/tools/food_lora/README.md
- Repositorio de la app QingKa: https://github.com/Yousaling0624/qingka
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Conjunto de datos ChineseFoodNet: no disponible en la informacion proporcionada
