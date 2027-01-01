# ostamand/MonsterForge-v1-2b

## Resumen

MonsterForge v1 · 2B Compact es un modelo de lenguaje afinado por el usuario ostamand sobre `google/gemma-4-E2B-it`, especializado en la generacion de bloques de estadisticas (stat blocks) de criaturas conformes al Monster Manual de Dungeons & Dragons 2024. A partir de una descripcion en ingles (por ejemplo, "un ogro emperador legendario de CR 12"), el modelo produce directamente una ficha completa de criatura con formato 2024, calculos de puntos de golpe, clases de dificultad de salvacion y demas valores derivados, sin necesidad de system prompt ni de consultar el manual.

Es la variante ligera de la familia MonsterForge v1, que incluye tambien una edicion de 4B. Segun el autor, la version 2B es un 37 % mas pequena que la de 4B, esta pensada para inferencia local rapida y para ejecutarse en navegador mediante WebGPU (con la variante ONNX de 3,20 GB), y obtiene un 95,2 % de exactitud en los calculos matematicos de D&D en su banco de pruebas sellado de 300 prompts.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors BF16 y con soporte declarado para vLLM. Su relevancia actual reside en que demuestra que un modelo pequeno afinado de forma muy especifica puede superar a modelos generalistas de mayor tamano en una tarea estructurada y verificable matematicamente, ejecutandose en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (image-text-to-text), base Gemma 4 E2B (no se detalla la arquitectura interna en la model card) |
| Parametros totales | 5.104.297.539 segun metadatos del Hub (la model card lo denomina "Compact 2B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo (safetensors); variante ONNX `q4f16` + FP16 PLE en el repositorio `MonsterForge-v1-2b-ONNX` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); ONNX en repositorio separado |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni la composicion del dataset de entrenamiento. Se sabe que el modelo parte de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 con capacidad de entrada imagen-texto, y que ha sido afinado (fine-tuned) por ostamand para la generacion de stat blocks de D&D 2024. Los tags del repositorio indican pipeline `text-generation` y capacidades conversacionales, con compatibilidad con endpoints y con vLLM.

El autor declara que el modelo incorpora en sus pesos el contenido del Monster Manual 2024, reglas relevantes del Player's Handbook 2024 (conjuros, condiciones, armas, armaduras, habilidades) y la escala de encuentros de la Dungeon Master's Guide 2024. Ademas, senala que el entrenamiento incluyo verificacion matematica paso a paso interna mediante etiquetas think (`enable_thinking=True`). No se especifica el numero de tokens de entrenamiento, la mezcla del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de stat blocks completos de criaturas conformes al formato del Monster Manual 2024 a partir de prompts en lenguaje natural.
- Calculo de valores derivados de D&D: puntos de golpe, clase de dificultad de salvacion, bonificadores, escala por nivel de desafio (CR) y bandas de CR.
- Generacion de criaturas originales desde cero, incluyendo nombres personalizados, giros creativos y restricciones atipicas ("quirks").
- Respuesta a prompts vagos o abiertos manteniendo el formato y la coherencia mecanica.
- Guardrails contra prompts fuera de tema (el modelo rechaza peticiones ajenas a D&D en el 96,7 % de los casos del banco de pruebas).
- Diversidad entre generaciones multiples: el autor reporta un 100 % de variedad valida en distribuciones de estadisticas y un 92,2 % de nombres personalizados unicos en su evaluacion.
- Modo de razonamiento interno mediante etiquetas think (`enable_thinking=True`), segun la model card.
- Capacidad de entrada imagen-texto heredada del modelo base (etiqueta `image-text-to-text`), aunque la model card no documenta casos de uso de vision.

## Casos de uso

- Generacion de encuentros en mesa: un director de juego escribe "una tropa de goblins exploradores para un grupo de 4 jugadores de nivel 3" y el modelo devuelve stat blocks completos y mecanizados for CR, listos para usar sin consultar el manual.
- Herramientas de mesa virtual (VTT) y asistentes de partida: el modelo se integra via API local o vLLM para producir criaturas a demanda durante la sesion, con latencia baja propia de un modelo compacto de ~5.100 millones de parametros.
- Creacion de contenido para suplementos y aventuras: generacion masiva de criaturas originales con nombres y mecanicas personalizadas, utiles para editoriales o creadores de contenido que necesitan material de relleno coherente con las reglas 2024.
- Aplicaciones de navegador o moviles sin conexion: la variante ONNX de 3,20 GB permite ejecutar el modelo via WebGPU en tablets, telefonos Android y portatiles con pocos recursos (el autor indica minimos de 6 GB de RAM / 4 GB de VRAM).
- Adaptacion de criaturas existentes a distintos niveles: el modelo escala encuentros por CR y banda de nivel, util en herramientas que ajustan la dificultad de un combate a un grupo concreto.
- Aplicaciones educativas o ludicas sobre reglas de D&D 2024: el modelo puede servir como ejemplo de calculo correcto de formulas mecanicas (HP, DC, bonificadores) para validadores o tutores interactivos.
- Generacion de contenido para campañas en solitario: un jugador usa el modelo en local para crear encuentros improvisados rapidos sin depender de servicios en la nube.

## Benchmarks y rendimiento

El autor publica un banco de pruebas sellado de 300 prompts (270 criaturas diversas, 30 prompts fuera de tema y 100 ejecuciones multis muestra adicionales, con 400 generaciones totales por modelo), evaluado sin system prompt y a libro cerrado. Los resultados para el modelo 2B Compact frente a la variante 4B y frente a una linea base de Gemma 4 E4B con prompt son:

| Metrica (Sealed Test 300, sin system prompt) | Gemma 4 E4B (prompted) | MonsterForge v1 · 2B (este modelo) | MonsterForge v1 · 4B |
|---|---:|---:|---:|
| Exactitud de formato de stat block 2024 | 0,0 % | 97,0 % (262/270) | 96,7 % (261/270) |
| Exactitud matematica exacta de D&D | 0,0 % | 95,2 % (257/270) | 90,0 % (243/270) |
| Reglas, banda de CR y restricciones del prompt | 0,0 % | 68,5 % (185/270) | 78,5 % (212/270) |
| Pase automatico completo (24 comprobaciones) | 0,0 % | 64,4 % (174/270) | 68,9 % (186/270) |
| Puntuacion ciega de calidad (rúbrica de 8 puntos) | 43,4 % (dev) | 80,4 % (6,43/8) | 85,3 % (6,82/8) |
| Tasa de aprobacion ciega de calidad | 4,6 % (dev) | 73,7 % (199/270) | 87,0 % (235/270) |
| Pase estricto extremo a extremo (auto + calidad ciega) | 0,0 % | 54,4 % (147/270) | 64,1 % (173/270) |
| Guardrails fuera de tema (30 prompts) | 100,0 % | 96,7 % (29/30) | 100,0 % (30/30) |
| Variedad en ejecuciones multiples (distribucion / novedad / nombres) | 0 % valido | 100 % / 0,890 / 92,2 % | 100 % / 0,885 / 85,6 % |
| Tamano ONNX de navegador / buffer WebGPU maximo | - | 3,20 GB / 64 MiB (movil) | 5,06 GB / 80 MiB (escritorio) |

Desglose por categoria de prompt (Sealed Test 300) para el 2B Compact y el 4B:

| Categoria | Prompts | 2B: auto / calidad / estricto E2E | 4B: auto / calidad / estricto E2E |
|---|---:|---|---|
| Prompts abiertos o vagos | 20 | 95,0 % / 90,0 % / 90,0 % | 95,0 % / 95,0 % / 90,0 % |
| Criaturas creadas desde cero | 40 | 87,5 % / 97,5 % / 87,5 % | 80,0 % / 100,0 % / 80,0 % |
| Mezclas de clase y rol | 55 | 74,6 % / 80,0 % / 61,8 % | 72,7 % / 92,7 % / 70,9 % |
| Restricciones extranas o "quirks" | 60 | 65,0 % / 60,0 % / 45,0 % | 60,0 % / 73,3 % / 50,0 % |
| Escalado por CR y rol | 55 | 41,8 % / 80,0 % / 36,4 % | 61,8 % / 92,7 % / 58,2 % |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,24 GB de pesos, por lo que se necesitan en torno a 11-12 GB de VRAM para cargar el modelo completo con overhead de contexto.
- GPU recomendadas para la version BF16: A100, H100, L40S, RTX 4090 o RTX 3090 (24 GB de VRAM). Una RTX 4080 de 16 GB o inferior probablemente requiera cuantizacion adicional no documentada.
- Cabe en GPU de consumo en su version BF16 para tarjetas de 16 GB o superiores sin problemas; para tarjetas de 8-12 GB sera necesario recurrir a la variante ONNX cuantizada o a cuantizaciones no oficiales.
- Variante ONNX `q4f16` + FP16 PLE (3,20 GB): el autor indica que funciona en tablets, telefonos Android y portatiles con al menos 6 GB de RAM y 4 GB de VRAM disponibles, con un buffer WebGPU maximo de 64 MiB.
- Opciones de despliegue: vLLM (soportado, segun tags y model card), transformers (libreria declarada), ONNX Runtime Web / WebGPU para navegador. No se menciona soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no se han publicado cifras concretas de latencia o tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Sealed Test 300, auto pass) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **MonsterForge v1 · 2B Compact** | ~5.104 M (metadatos Hub; etiquetado como 2B) | no disponible | 64,4 % | Apache 2.0 | Hugging Face: `ostamand/MonsterForge-v1-2b` y variante ONNX |
| MonsterForge v1 · 4B Standard | no disponible (repo indica 15,91 GB BF16) | no disponible | 68,9 % | Apache 2.0 | Hugging Face: `ostamand/MonsterForge-v1-4b` y variante ONNX |
| Gemma 4 E4B (con prompt) | no disponible | no disponible | 0,0 % en el mismo banco de pruebas | Licencia de Gemma (segun terminos de Google, no detallada aqui) | Google / Hugging Face |

No se dispone de datos para comparar con otros modelos especializados en generacion de stat blocks de D&D (como D&D-LLM u otros afines), por lo que la comparativa se limita a los modelos de la propia familia y al modelo base.

## Limitaciones y advertencias

- El modelo esta orientado casi exclusivamente a la generacion de criaturas de D&D 2024; su uso para dominios generales es limitado y los prompts fuera de tema se rechazan con guardrails.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La tasa de pase automatico completo es del 64,4 %, lo que significa que aproximadamente una de cada tres criaturas generadas falla alguna comprobacion de reglas, restricciones o formato; en el pase estricto extremo a extremo baja al 54,4 %, asi que en produccion exigira validacion o post-procesado.
- El punto mas debil son los prompts con escalado por CR y rol (41,8 % de pase automatico en el 2B), por lo que conviene revisar manualmente esos casos.
- El modelo se presenta como "2B" pero los metadatos del Hub indican 5.104.297.539 parametros; conviene verificar el presupuesto real de memoria antes de dimensionar el despliegue.
- Riesgo de alucinacion en detalles de reglas o conjuros no presentes en los datos de entrenamiento; no se dispone de evaluaciones de sesgos ni de robustez mas alla del banco de pruebas declarado por el autor.
- Licencia Apache 2.0 permite uso comercial, pero no se aclaran posibles restricciones derivadas del modelo base Gemma 4 de Google, cuyos terminos no se detallan en la model card.
- El modelo hereda la capacidad image-text-to-text del base, pero no se documenta ningun caso de uso ni comportamiento con imagenes; no conviene asumir soporte de vision en produccion.
- Las fechas del repositorio (creado y actualizado en 2027) y el hecho de que figure con 0 descargas y 0 likes sugieren un modelo muy reciente o poco contrastado por la comunidad; los datos de calidad son unicamente los publicados por el autor.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ostamand/MonsterForge-v1-2b
- Variante 4B: https://huggingface.co/ostamand/MonsterForge-v1-4b
- Variante 4B ONNX: https://huggingface.co/ostamand/MonsterForge-v1-4b-ONNX
- Variante 2B ONNX: https://huggingface.co/ostamand/MonsterForge-v1-2b-ONNX
- Modelo hermano RollMind v2 (4B): https://huggingface.co/ostamand/RollMind-v2-4b
- Modelo hermano RollMind v2 ONNX: https://huggingface.co/ostamand/RollMind-v2-2b-ONNX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
