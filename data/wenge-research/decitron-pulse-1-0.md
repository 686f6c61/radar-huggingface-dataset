# wenge-research/Decitron-Pulse-1.0

## Resumen

Decitron Pulse 1.0 es un motor de decision textual publicado por wenge-research. No es un modelo generativo al uso: recibe un estado y un diccionario de preguntas de tipo `choice` (eleccion entre opciones) o `noul` (si/no) y devuelve una distribucion de probabilidad y la opcion lider para cada pregunta. Combina dos familias de modelos distintos (Gemma y Qwen) sobre una unica GPU, con enrutado y votacion probabilistica entre ellas.

El modelo se apoya en checkpoints derivados de terceros: MachinePulseAI/karpo-decision-31B, PelaAI/KnowLine-31B-Gen2, tardellirs/duumvir-decider, vllm-sr/d3-ultra y tattrongvu/Jeffan-27B-1211. La propuesta es relevante porque demuestra un patron de despliegue poco comun: reutilizar pesos FP8 de varios modelos base, aplicar correcciones BF16 de bajo rango y liberar proyecciones grandes para que dos decodificadores coexistan en memoria, todo bajo licencia Apache 2.0.

El autor reporta un Decision Index de 75,95 sobre la suite publica 0.3, con 140.178 peticiones puntuadas y cero errores del runner. Es un dato de validacion usada para ajustar umbrales y orden de revisores, no una medida en datos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos familias de decodificadores (Gemma y Qwen) con enrutado y votacion probabilistica; proyecciones FP8 compartidas y correcciones BF16 de bajo rango |
| Parametros totales | No disponible de forma agregada; el adaptador de revision contiene 1.740.636.160 parametros de factores |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible; el enrutado usa umbrales de 4.000 caracteres (peticion corta) y 1.600.000 caracteres / 64 preguntas para saltar Qwen |
| Tipos de cuantizacion | FP8 rowwise en pesos compartidos de Karpo; FP8 nativo en Jeffan; factores BF16 de rango 256; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (delta.safetensors de 3.481.362.592 bytes) mas tensores y tokenizadores obtenidos de los checkpoints upstream fijados |

## Arquitectura y entrenamiento

El motor orquesta dos lectores con estado de ejecucion separado. La rama Gemma usa MachinePulseAI/karpo-decision-31B con pesos FP8 rowwise y correcciones BF16 que cubren 410 proyecciones, incluida la normalizacion final de KnowLine; el adaptador de bajo rango tardellirs/duumvir-decider actua como revisor sobre PelaAI/KnowLine-31B-Gen2, cuyo layout y codigo de prompt provienen de su distribucion upstream fijada. La rama Qwen conserva las proyecciones FP8 nativas de Jeffan-27B-1211 y aplica d3-ultra como aproximacion: se carga D3 primero para restaurar tokenizador, embeddings, normalizacion, tensores pequenos, prompt, readout, temperatura y manejo de estado prefijo-bidireccional, y despues se liberan sus proyecciones grandes. Jeffan se enlaza a 257 operaciones FP8 compartidas que cubren 400 proyecciones en 64 capas, con su propio layout de atencion completa no causal.

La extraccion se realiza en CPU con `tools/rebuild_reviewer.py`, que calcula `Δ = W_Jeffan − W_D3` y recolecta activaciones de Jeffan sobre 32 prompts sinteticos sin etiquetas (5.024 tokens). Con `C = XᵀX + 0.1 tr(XᵀX) I / d`, un range finder aleatorizado con dos pasos de potencia estima el subespacio de salida dominante de `Δ C Δᵀ`, y dos factores BF16 balanceados de rango 256 representan `BA ≈ U(UᵀΔ)`. En servicio se aplica `FP8_Jeffan(x) − B(Ax)` con la activacion original para la rama de bajo rango. El autor advierte que ni la cuantizacion ni la reduccion de rango son neutras: ambas pueden alterar decisiones o confianza.

La votacion probabilistica combina distribuciones normalizadas alineadas por ID de opcion. Primero se ejecuta Karpo; si en peticiones cortas (hasta cuatro preguntas y 4.000 caracteres) la confianza de Karpo baja de 0,90, se consulta KnowLine y se combina `G = 0.60 Karpo + 0.40 KnowLine`. Despues se ejecuta Jeffan, y con voto Gemma disponible las consultas de mas de 1.600.000 caracteres o 64 preguntas saltan Qwen. La confianza de una peticion es el minimo de la probabilidad maxima entre sus preguntas, y el margen es la minima diferencia entre las dos opciones superiores. No se documenta entrenamiento con RLHF ni DPO.

## Capacidades

- Clasificacion y decision sobre opciones multiples (`choice`), devolviendo distribucion completa y opcion lider.
- Preguntas booleanas (`noul`), devolviendo la probabilidad de verdadero.
- Votacion probabilistica entre dos familias de modelos con umbrales de confianza y margen.
- Enrutado adaptativo por tamano de peticion (caracteres y numero de preguntas).
- Ejecucion de dos familias de decodificadores sobre una unica GPU mediante pesos FP8 compartidos y adaptadores de bajo rango.
- Extraccion reproducible de subespacios de diferencia entre checkpoints (`rebuild_reviewer.py`).
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutado de decisiones en pipelines de datos: el motor consume un estado estructurado y un diccionario de preguntas y devuelve probabilidades calibradas por opcion, lo que permite fijar umbrales de aceptacion automatica y derivar a revision humana los casos con margen bajo.
- Clasificacion de tickets o incidencias: con preguntas booleanas y de eleccion sobre el texto del ticket, se obtiene una distribucion por categoria y una probabilidad de escalado, usando la rama Gemma para peticiones cortas y la votacion con KnowLine cuando la confianza cae por debajo de 0,90.
- Moderacion y filtrado con doble comprobacion: la combinacion `0.60 Karpo + 0.40 KnowLine` en peticiones cortas reduce el riesgo de decisiones aisladas erroneas en preguntas sensibles.
- Analisis de documentos extensos: el umbral de 1.600.000 caracteres y 64 preguntas permite procesar entradas muy largas saltando Qwen y manteniendo el voto Gemma, util para revisiones masivas de contratos o informes.
- Evaluacion comparativa de modelos: el motor sirve como banco de pruebas para medir Decision Index y latencia de un ensemble frente a decodificadores individuales, con artefactos de puntuacion verificables por SHA-256.
- Servicio de baja latencia en produccion: el autor reporta una media de 385,1 ms por peticion exitosa (mediana 171,1 ms, P80 473,3 ms) en una RTX PRO 6000 Blackwell, adecuado para decisiones sincronas en linea.
- Auditoria de procedencia de pesos: el manifiesto registra direccion de extraccion y hashes auxiliares, lo que facilita trazabilidad en entornos regulados que exigen conocer el origen de cada tensor.

## Benchmarks y rendimiento

| Metrica (suite publica 0.3) | Valor |
|---|---:|
| Decision Index | 75,95 |
| Registros del runner | 140.620 |
| Peticiones puntuadas | 140.178 |
| No soportadas sobre todas las peticiones | 0 |
| No soportadas entre las puntuadas | 0 |
| Errores del runner | 0 |
| Latencia media (peticiones exitosas) | 385,1 ms |
| Latencia mediana | 171,1 ms |
| Latencia P80 | 473,3 ms |

Las mediciones se realizaron con una NVIDIA RTX PRO 6000 Blackwell Server Edition y un solo proceso. La latencia incluye renderizado, tokenizacion, enrutado, forwards, calculo de probabilidades y sincronizacion, y excluye carga y warmup. El prefijo verificado de 79.084 filas del fichero final tiene SHA-256 `76b68f0b9e40111bfd19f3232a4b7af2b1b6788b013092d12e7c264cc85d3fcf`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 3,5 GB y el adaptador de revision 3.481.362.592 bytes, pero en servicio se cargan tensores y tokenizadores de los checkpoints upstream, por lo que el consumo real es mayor.
- GPU recomendada segun el autor: NVIDIA RTX PRO 6000 Blackwell Server Edition, una unica unidad y un solo proceso.
- Cabe en GPU consumer: no disponible; no se documentan pruebas en RTX 4090 ni similares.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El despliegue se describe mediante el codigo de inferencia incluido y el script `tools/rebuild_reviewer.py` para la extraccion en CPU.
- Latencia y throughput: media 385,1 ms, mediana 171,1 ms y P80 473,3 ms por peticion exitosa; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decitron Pulse 1.0 | Ensemble de decision (Gemma + Qwen) | No disponible agregado; adaptador de 1.740.636.160 factores | No disponible | Apache 2.0 | Hugging Face |
| MachinePulseAI/karpo-decision-31B | Decodificador base de la rama Gemma | 31B (segun nombre) | No disponible | No disponible | Hugging Face |
| PelaAI/KnowLine-31B-Gen2 | Revisor de la rama Gemma | 31B (segun nombre) | No disponible | No disponible | Hugging Face |
| tattrongvu/Jeffan-27B-1211 | Decodificador base de la rama Qwen | 27B (segun nombre) | No disponible | No disponible | Hugging Face |
| vllm-sr/d3-ultra | Aproximacion sobre Jeffan | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El Decision Index de 75,95 se obtuvo en una suite de validacion usada para ajustar pesos, orden de revisores y umbrales de confianza; el autor advierte que en datos no vistos los resultados pueden diferir.
- La evaluacion privada Full de rendimiento y latencia la realizan los mantenedores de Decision Index por separado.
- La cuantizacion FP8 y la reduccion de rango a 256 pueden cambiar decisiones o niveles de confianza respecto a los modelos originales.
- Solo se declara soporte de ingles; no hay evidencia de comportamiento multilingue.
- El motor no genera texto libre: su salida se limita a distribuciones y opciones lideres sobre preguntas predefinidas.
- La rama Qwen se omite en consultas de mas de 1.600.000 caracteres o 64 preguntas cuando hay voto Gemma, lo que reduce la cobertura del ensemble en entradas muy grandes.
- La licencia Apache 2.0 cubre el artefacto publicado, pero los checkpoints upstream tienen sus propias condiciones que deben verificarse antes de uso comercial.
- El modelo se apoya en codigo de prompt y layout de terceros fijados por commit; cambios en esos repositorios pueden romper la reproducibilidad.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wenge-research/Decitron-Pulse-1.0
- Decision Index (instrucciones de envio): https://github.com/apolinario/decision-index#submitting-a-model-to-the-leaderboard
- MachinePulseAI/karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B/tree/b8e6fd7463cea8662c556d6257955d7ef9c10d19
- tardellirs/duumvir-decider: https://huggingface.co/tardellirs/duumvir-decider/tree/2931a822d9add1014e73959bb649864528110104
- PelaAI/KnowLine-31B-Gen2: https://huggingface.co/PelaAI/KnowLine-31B-Gen2/tree/fd99a9ed2255d8a67dd47a44cc429e638f611593
- tattrongvu/Jeffan-27B-1211: https://huggingface.co/tattrongvu/Jeffan-27B-1211/tree/f0ce7043ca32ebfe6613615e573a5010bda7228a
- vllm-sr/d3-ultra: https://huggingface.co/vllm-sr/d3-ultra/tree/3ac9ff15579ca9193a0d44f4fa9056f2ea62731d
- Adaptador de revision (reviewer.json): https://huggingface.co/wenge-research/Decitron-Pulse-1.0/blob/main/reviewer.json
