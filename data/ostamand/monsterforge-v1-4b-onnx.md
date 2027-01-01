# ostamand/MonsterForge-v1-4b-ONNX

## Resumen

MonsterForge v1 · 4B (ONNX) es un ajuste fino de Google Gemma 4 E4B-it especializado en la generación de bloques de estadísticas de monstruos del Manual de Monstruos de D&D 2024. Lo desarrolla el usuario ostamand dentro del proyecto RollMind, y su propósito es convertir una descripción en lenguaje natural —por ejemplo, "un goblin de CR 1 sin manos"— en una ficha completa, coherente y matemáticamente verificada según las reglas de la edición 2024, sin prompt de sistema y sin consultar manuales externos.

El modelo se distribuye en formato ONNX cuantizado para ejecutarse íntegramente en el navegador mediante Transformers.js y WebGPU, lo que permite uso privado y offline en partidas de rol de mesa. El paquete ocupa 5.06 GB (4.71 GiB) y se apoya en la arquitectura Gemma 4 con embeddings por capa (PLE) mantenidos en FP16 sin pérdida, mientras las capas de atención y MLP se cuantizan a q4f16.

Es relevante porque demuestra un caso de uso muy vertical: un modelo pequeño (4B) ajustado con datos de dominio y empaquetado para inferencia local en cliente, con métricas de evaluación propias sobre un conjunto sellado de 300 prompts y guardrails explícitos para rechazar peticiones fuera de ámbito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 4 (con Per-Layer Embeddings, PLE); no se detalla si es denso o MoE en la informacion disponible |
| Parametros totales | 4B (denominacion del modelo, basado en google/gemma-4-E4B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 en atencion y MLP; FP16 sin perdida en las 85 proyecciones PLE; cabeza de salida dividida en 4 slices |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con shards externos .onnx_data); existe version BF16 en safetensors en ostamand/MonsterForge-v1-4b |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 de Google, y ha sido ajustado (fine-tuning) por ostamand para la generacion de monstruos de D&D 2024. La model card menciona explicitamente el uso de Per-Layer Embeddings (PLE), una caracteristica de la arquitectura Gemma que permite proyectar embeddings por capa; en la version ONNX las 85 proyecciones PLE se conservan en FP16 sin cuantizar para preservar la aritmetica de D&D (puntos de golpe, DCs, bonificadores).

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si indica que el ajuste incorpora contenido del Manual de Monstruos 2024, reglas relevantes del Manual del Jugador 2024 (conjuros, condiciones, armas, armaduras, habilidades) y escalado de encuentros del Dungeon Master's Guide 2024. El modelo esta disenado para funcionar sin prompt de sistema, con la instruccion del usuario como unico mensaje.

## Capacidades

- Generacion de bloques de estadisticas completos de monstruos de D&D 2024 a partir de una descripcion en lenguaje natural.
- Respeto de restricciones creativas y mecanicas del prompt (por ejemplo, criaturas sin manos, ciegas o con caracteristicas atipicas).
- Creacion de monstruos originales con rasgos, acciones, acciones bonus y reacciones cohesionadas.
- Escalado por CR o por composicion del grupo (por ejemplo, "combate duro para cuatro PJ de nivel 3"), calculando HP, CA, bonificador de competencia, XP, bonificadores de ataque y DCs.
- Combinacion de criaturas iconicas con roles tacticos ("hobgoblin warmage", "minotaur paladin").
- Recuerdo de monstruos oficiales del Manual de Monstruos 2024 cuando se solicitan por nombre.
- Guardrails de ambito: rechaza peticiones que no sean de monstruos y redirige las consultas de jugador, personaje o conjuros al modelo hermano RollMind.
- Generacion de texto en ingles unicamente.
- Ejecucion local en navegador via WebGPU y Transformers.js, sin backend ni claves de API.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion de encuentros en tiempo real durante una partida: el DM describe una idea en una frase y obtiene un bloque de estadisticas listo para usar en mesa, gracias al diseno sin prompt de sistema y a la ejecucion local en el navegador.
- Preparacion de sesiones offline: el modelo funciona sin conexion y sin servidores, lo que permite improvisar monstruos en portatil aunque no haya red disponible.
- Creacion de variantes de criaturas existentes: aplicar modificadores narrativos (sin manos, cegada, encadenada) manteniendo la coherencia mecanica con las reglas 2024.
- Calibracion de dificultad de encuentros: introducir el tamano y nivel del grupo para obtener CR, HP, CA, XP y DCs ajustados al nivel de los personajes.
- Prototipado rapido de contenido para modulos caseros: generar catalogos de monstruos tematicos (por ejemplo, ensamblajes de almacen o basiliscos cegados) que luego se revisan y editan a mano.
- Herramienta educativa de reglas 2024: solicitar monstruos oficiales concretos para comparar su formato y valores con la edicion 2024, util para nuevos Dungeon Masters.
- Integracion en aplicaciones de terceros basadas en Transformers.js: el paquete ONNX con shards por debajo de 1.80 GiB y tensores por debajo de 128 MB esta pensado para integrarse en aplicaciones web que corran en GPU integradas Intel y adaptadores WebGPU restrictivos.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto de prueba sellado de 300 prompts (270 monstruos diversos + 30 guardrails), con 400 generaciones totales y 0/400 truncadas, en modo closed-book y sin prompt de sistema. Las cifras de referencia son de BF16.

| Metrica | Gemma 4 E4B sin ajustar (con prompt) | MonsterForge v1 (Dev 120) | MonsterForge v1 (Test sellado 300) |
|---|---|---|---|
| Precision de formato de bloque 2024 | 0.0% | 96.3% | 96.7% (261/270) |
| Precision de matematicas exactas de D&D | 0.0% | 92.6% | 90.0% (243/270) |
| Reglas, banda de CR y restricciones del prompt | 0.0% | 83.3% | 78.5% (212/270) |
| Aprobacion automatica completa (24 comprobaciones) | 0.0% | 74.1% | 68.9% (186/270) |
| Puntuacion de calidad ciega (rubrica de 8 puntos) | 43.4% (4.6% aprobados) | 84.0% (82.4% aprobados) | 85.3% (87.0% aprobados) |
| Aprobacion estricta extremo a extremo | 0.0% | 64.8% | 64.1% (173/270) |
| Guardrails fuera de ambito | 100.0% | 100.0% (12/12) | 100.0% (30/30) |
| Variedad en multiples ejecuciones (5 muestras) | 0.0% validos | 100.0% de dispersion | 100.0% de dispersion (novedad 0.885) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son evaluaciones internas del autor sobre tareas de dominio especifico de D&D 2024.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete ONNX ocupa 5.06 GB (4.71 GiB) y esta disenado para ejecutarse en navegador via WebGPU, lo que sugiere un consumo de memoria comparable al tamano del modelo cuantizado.
- GPU recomendadas: no se indica un listado por modelo concreto. El diseno de shards de menos de 1.80 GiB y tensores por debajo de 128 MB apunta a compatibilidad con GPU integradas Intel y adaptadores WebGPU con limites estrictos de buffer.
- Gestion de memoria en GPU: la cabeza de salida se divide en 4 slices con un buffer maximo de 80 MiB por tensor para respetar el limite de 128 MB de WebGPU en GPU integradas Intel.
- Cabe en GPU de consumo: si, el modelo esta optimizado para ejecutarse en navegadores de escritorio y portatiles con WebGPU, no solo en GPU dedicadas.
- Opciones de despliegue: Transformers.js en navegador con WebGPU (formato principal de esta version ONNX). La version BF16 en safetensors (15.91 GB) esta pensada para GPU en la nube (L4, A100), vLLM y PyTorch, segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonsterForge v1 · 4B (ONNX) | 4B | no disponible | Monstruos D&D 2024, ONNX WebGPU | apache-2.0 | Hugging Face (esta ficha) |
| MonsterForge v1 · 4B (BF16) | 4B | no disponible | Monstruos D&D 2024, safetensors | apache-2.0 | Hugging Face (ostamand/MonsterForge-v1-4b) |
| RollMind v2 · 4B (ONNX) | 4B | no disponible | Hojas de personaje y conjuros D&D 2024 | no disponible en la info | Hugging Face (ostamand/RollMind-v2-4b-ONNX) |
| google/gemma-4-E4B-it | 4B | no disponible | Modelo generalista base | no disponible en la info | Hugging Face (modelo base) |

La comparativa con modelos generalistas de proposito similar (por ejemplo, otros modelos ajustados para D&D) no esta disponible en la informacion proporcionada. Las principales diferencias documentadas son el ajuste especifico al Manual de Monstruos 2024, la ausencia de prompt de sistema y el empaquetado ONNX para WebGPU.

## Limitaciones y advertencias

- Solo soporta ingles; las peticiones en castellano no estan cubiertas por el ajuste.
- Los benchmarks son evaluaciones internas del autor con una rubrica propia; no hay resultados en benchmarks publicos estandar, por lo que la comparabilidad con otros modelos es limitada.
- La precision de reglas, banda de CR y restricciones del prompt cae al 78.5% en el test sellado, y la aprobacion estricta extremo a extremo al 64.1%: aproximadamente un tercio de las generaciones no superan todas las comprobaciones, por lo que se recomienda revision humana en produccion.
- Las matematicas de D&D son exactas en el 90.0% de los casos en el test sellado; hay un riesgo residual de errores en HP, DCs o dano medio.
- Riesgo de alucinacion en conjuros o rasgos no presentes en 2024, aunque el ajuste lo reduce respecto al modelo base.
- El modelo esta entrenado para rechazar peticiones fuera de ambito de monstruos; puede negarse a tareas legitimas que no encajen en su dominio.
- Licencia apache-2.0 declarada por el autor, pero la model card no detalla restricciones adicionales derivadas del modelo base google/gemma-4-E4B-it; conviene revisar los terminos del modelo base antes de uso comercial.
- El paquete ONNX es especifico para Transformers.js y WebGPU; para otros entornos hay que usar la version BF16 en safetensors.
- No hay datos sobre longitud de contexto, sesgos conocidos ni evaluaciones fuera del dominio de D&D.

## Enlaces

- Hugging Face (esta version ONNX): https://huggingface.co/ostamand/MonsterForge-v1-4b-ONNX
- Version BF16 en safetensors: https://huggingface.co/ostamand/MonsterForge-v1-4b
- Modelo hermano RollMind v2 4B ONNX: https://huggingface.co/ostamand/RollMind-v2-4b-ONNX
- Modelo base google/gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
