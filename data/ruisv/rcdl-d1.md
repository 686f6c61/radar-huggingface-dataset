# ruisv/rcdl-d1

## Resumen

`rcdl-d1` es una conversion cuantizada del modelo de decision LiquidAI/d1-2B (derivado de LFM3-VL-2B) preparada por el usuario ruisv para ejecutarse en la NPU de los SoC Rockchip RK3588, RK3588S y RK3576. No es un modelo de generacion de texto libre: responde preguntas con nombre sobre un estado (texto, cualquier valor JSON o imagenes) en un unico forward pass, devolviendo probabilidades de si/no, opciones, niveles, numeros, fechas, estimaciones o cajas delimitadoras de objetos.

La relevancia practica esta en el empaquetado: todos los pesos lineales del modelo de lenguaje se han cuantizado a int8 (escalas por canal de salida tras rotaciones de Hadamard, activaciones cuantizadas por token) y el codificador de vision a float16 en nueve piezas, de modo que el modelo cabe en una placa embebida y se ejecuta sin `librknnrt`, `rkllm` ni `rknn-toolkit2`, accediendo directamente al driver kernel `rknpu`.

El autor reporta que sobre 51 peticiones y 177 preguntas (en ingles y chino, 12 con imagenes) esta build coincide con el runner de Liquid AI en float32 en todas las respuestas salvo una, con probabilidades dentro de 0,03 y cajas con IoU de 0,97 o superior. El modelo base tiene 2B parametros; el repositorio ocupa 2,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL-2B adaptada a modelo de decision (d1); capas lineales en NPU int8, convoluciones, atencion y normas en CPU float32; codificador de vision float16 en NPU en nueve piezas |
| Parametros totales | 2B (modelo base LiquidAI/d1-2B / LFM3-VL-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | `max_context=8192` en el ejemplo de carga; el modelo admite estados de al menos 3.849 tokens en las mediciones publicadas |
| Tipos de cuantizacion | int8 con escala por canal de salida (pesos lineales del LM); float32 para normas y convoluciones; float16 para vision; presupuesto de imagen de hasta 640 patches de 16x16 (hasta 147.456 pixeles) |
| Idiomas soportados | en, zh |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (`weights.safetensors`, 1652,9 MB) + `.rnpu` (vision, 380,0 MB) + `vision_640.npz` + `model.json`; libreria `rcdl` |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/d1-2B (revision `8d1a2371`), descrito en la model card como LFM3-VL-2B entrenado adicionalmente para tareas de decision. La tarea no es autoregresiva: el modelo evalua el estado y todas las preguntas en un unico forward pass, con una mascara de atencion especifica de d1 en las capas globales (el estado ve todas las preguntas; cada pregunta ve el estado y a si misma). La salida se calibra con las tablas y la temperatura del checkpoint, en las formas de la libreria `system_one` de Liquid AI.

La conversion de ruisv reorganiza el modelo para RK3588: las capas lineales del LM van en int8 con rotaciones de Hadamard y cuantizacion de activaciones por token, mientras que las convoluciones, la atencion en capas globales y las normas se ejecutan en CPU en float32. El encoder de vision se divide en nueve piezas `.rnpu` en float16, con las convoluciones 3x3 intermedias en CPU y sus pesos en `vision_640.npz`. El prompt se construye token a token igual que en el runner original de Liquid AI. No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponderian al modelo upstream, no a esta conversion.

## Capacidades

- Decisiones sobre un estado: probabilidad de si/no, eleccion entre opciones, nivel, lectura de texto, numero o fecha desde el estado, estimacion y cajas delimitadoras de objetos en imagenes.
- Evaluacion conjunta de estado y multiples preguntas en una sola pasada (`decide`), con medias publicadas para 1, 4 y 16 preguntas.
- Entrada multimodal: texto, valores JSON y hasta 12 peticiones con imagen en el conjunto de pruebas del autor; presupuesto de imagen de hasta 147.456 pixeles.
- Multilingue limitado a ingles y chino, con 177 preguntas de prueba en ambos idiomas.
- Ejecucion en NPU de Rockchip RK3588/RK3588S/RK3576 mediante acceso directo al driver `rknpu` (RKNPU 0.9.x).
- No genera texto libre: las respuestas son probabilidades, etiquetas y valores calibrados.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion de incidencias en el borde: enviar una descripcion en texto o JSON y obtener la probabilidad de si/no o el nivel de severidad en una sola pasada, sin generar texto, lo que reduce latencia y coste en dispositivos sin GPU.
- Moderacion o triaje de contenido en cajas set-top box, camaras IP o gateways con RK3588: el modelo evalua un estado textual o una imagen en 0,4-0,8 s y devuelve una decision calibrada.
- Inspeccion visual en industrial edge: con el encoder en NPU y hasta 147.456 pixeles, se pueden consultar cajas delimitadoras de objetos sobre una imagen en aproximadamente 0,8 s para tres preguntas.
- Extraccion de campos desde JSON o texto estructurado: leer numeros, fechas o cadenas concretas con probabilidad asociada, util en pipelines de telemetria donde no interesa un chatbot sino un valor y su confianza.
- Rutas de decision multi-pregunta: hasta 16 preguntas sobre el mismo estado en unos 1,5 s para estados de 183 tokens, opcion razonable para arbitrar reglas de negocio en un router o gateway.
- Sistemas embebidos sin conectividad con requisitos de privacidad: el modelo y su codebook int8 caben en unos 2 GB de pesos, con requisitos indicados de unos 3,5 GB de memoria libre, y se ejecutan localmente en la placa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si existen mediciones de fidelidad y latencia del autor para esta conversion:

| Metrica | Resultado |
|---|---|
| Fidelidad frente a Liquid AI runner en float32 (51 peticiones, 177 preguntas, 12 con imagen) | Misma respuesta salvo 1 pregunta (score en el limite entre dos niveles: 0,492 en float32 frente a 0,503 en esta build) |
| Diferencia en probabilidades | <= 0,03 |
| Solapamiento de cajas | IoU >= 0,97 |
| Latencia, estado de 183 tokens | 0,409 s (1 pregunta), 0,641 s (4), 1,553 s (16) |
| Latencia, estado de 963 tokens | 2,104 s (1), 2,441 s (4), 3,692 s (16) |
| Latencia, estado de 3.849 tokens | 13,308 s (1), 13,996 s (4), 16,634 s (16) |
| Latencia con imagen (3 preguntas, 147.456 pixeles) | 0,831 s en total |

Medido en RK3588S con kernel BSP 6.1.118, driver NPU 0.9.8, NPU a 1 GHz, DDR a 2.112 MHz y governor de CPU en `performance`, con medianas de tres llamadas tras un calentamiento (RCDL 0.14.0).

## Requisitos de hardware

- Placas soportadas: Rockchip RK3588, RK3588S (RCDL 0.10.1+) y RK3576 (RCDL 0.12.0+), con driver NPU de kernel BSP (RKNPU 0.9.x) y el usuario en los grupos `video` y `render`.
- Memoria: aproximadamente 3,5 GB libres, segun la model card.
- Almacenamiento: el repositorio ocupa 2,1 GB; los pesos del LM en int8 son 1.652,9 MB y el encoder de vision 380,0 MB.
- No es un modelo para GPU de escritorio: la build depende del driver `rknpu` y de la libreria `rcdl`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: `conda create -n rcdl -c https://mirrors.ruis.ai/conda -c conda-forge "rcdl>=0.10.1"` y `hf download ruisv/rcdl-d1 --include "d1-2b-w8/*"`.
- Latencia observada: 0,4 s para estados cortos con una pregunta; 13-16 s para estados de ~3.800 tokens.
- Reparto de computo: lineales del LM en NPU int8, vision en NPU float16, convoluciones/atencion/normas en CPU float32 (la latencia depende del CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ruisv/rcdl-d1 (esta build) | 2B | hasta 8.192 (ejemplo) | safetensors + `.rnpu` (rcdl) | LFM Open License v1.0 | Hugging Face, solo para RK3588/RK3576 |
| LiquidAI/d1-2B (upstream) | 2B | no disponible | checkpoint original | LFM Open License v1.0 | Hugging Face |
| LiquidAI LFM3-VL-2B (base del upstream) | ~2B | no disponible | no disponible en la informacion disponible | no disponible en la informacion disponible | Hugging Face |
| Otros decisores pequenos en edge | no disponible | no disponible | GGUF / rkllm | variable | no disponible en la informacion disponible |

La comparativa cuantitativa con alternativas ejecutables en NPU no esta disponible en la informacion proporcionada; el punto distintivo de esta build es el formato `.rnpu` con acceso directo a `rknpu` y la evaluacion conjunta de multiples preguntas sin generacion de texto.

## Limitaciones y advertencias

- Licencia restrictiva: LFM Open License v1.0 (no Apache-2.0). Uso comercial permitido solo a entidades legales con ingresos anuales agregados inferiores a 10 millones de USD; por encima se requiere licencia de Liquid AI. Uso no comercial para organizaciones sin animo de lucro.
- La conversion es de RCDL (ruisv), no de Liquid AI; Liquid AI no la ha hecho ni revisado.
- Requiere RCDL 0.10.1 o superior: segun la model card, RCDL 0.10.0 construye mal el prompt de d1 cuando tiene 66, 194, 322... tokens (multiplos impares de 64 mas 2).
- Solo ingles y chino; no se documentan otros idiomas.
- No genera texto: no sirve para chat, resumen, generacion de codigo ni razonamiento abierto.
- Precisicion limitada en puntuaciones cerca de fronteras: hay al menos un caso documentado en el que una probabilidad acumulada (0,492 vs 0,503) cae en lados distintos del umbral 0,5 y cambia el nivel asignado.
- Latencia elevada para estados largos (13-16 s con ~3.800 tokens) y dependiente del governor de CPU y del reloj de NPU.
- Hardware y software muy especificos: kernel BSP con RKNPU 0.9.x, grupos `video` y `render`, y driver `rknpu`; no se documenta compatibilidad con otros aceleradores.
- No se detallan sesgos conocidos, datos de entrenamiento ni risks de alucinacion especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-d1
- Modelo base upstream: https://huggingface.co/LiquidAI/d1-2B (revision `8d1a2371`)
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Guia de decisiones con d1: https://github.com/ruisv/rcdl/blob/main/docs/LLM.md#decisions-with-d1
- Licencia (copia en el repo): https://huggingface.co/ruisv/rcdl-d1/blob/main/d1-2b-w8/LICENSE
- Liquid AI (licencias): https://www.liquid.ai/
