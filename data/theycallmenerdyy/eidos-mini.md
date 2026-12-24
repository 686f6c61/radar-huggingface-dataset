# theycallmenerdyy/Eidos-Mini

## Resumen

Eidos-Mini (identificado en su model card como Eidos-Mini-Dense) es una edicion en BF16 puro del modelo Nanbeige4.3-3B, publicada por el usuario theycallmenerdyy en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una compresion de pesos: parte del checkpoint original de Nanbeige4.3-3B (revision 2840e39d4ab7) y reduce el numero de parametros de 4.169.800.704 a 3.389.006.080, es decir, un factor de compresion de 1,2304x, manteniendo la arquitectura, el tokenizador, la plantilla de chat y los ajustes de generacion del modelo base.

El resultado es un checkpoint de 3,39 mil millones de parametros en bfloat16 (6,778 GB en bytes de tensores) frente a los 8,340 GB del original, lo que facilita el despliegue en GPU con menos memoria. La model card reporta mejoras de perplejidad en varios conjuntos de evaluacion (Cosmo PPL, Code+Math PPL y Chat-Val PPL) junto con una ligera perdida en tareas de QA factual y matematicas.

Es relevante ahora porque aparece como una alternativa mas ligera y sin cuantizacion del modelo base, con soporte de modo de razonamiento (etiquetas think) y modo de agente/herramientas. Aun asi, se trata de un modelo muy reciente (creado el 10 de diciembre de 2026), con 0 descargas y 1 like en el momento de la consulta, y su documentacion es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Nanbeige4.3-3B (detalles de capas no disponibles) |
| Parametros totales | 3.389.006.080 (3.389,01 M) frente a los 4.169.800.704 del base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no indicada de forma explicita; la configuracion de ejemplo usa max new tokens de 65.536 en tareas agente y 131.072 en razonamiento |
| Tipos de cuantizacion | BF16 puro, sin cuantizacion (la model card no menciona GGUF ni otros formatos) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch BF16 personalizado (eidos_mini_bf16.pt), no compatible con AutoModel de Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura, el tokenizador y la plantilla de chat de Nanbeige4.3-3B. La model card no describe la arquitectura interna (numero de capas, dimensiones, atencion lineal, etc.), por lo que cualquier detalle adicional figura como no disponible. Lo que si se documenta es el proceso de compresion: se parte del checkpoint nativo y se reduce el numero de parametros mediante transformaciones sobre los pesos (los archivos de evaluacion incluidos sugieren tecnicas tipo ZeroSGD, Hadamard y "golden slide", pero la model card no explica el procedimiento).

No se indica que haya habido re-entrenamiento, RLHF, DPO ni nuevos datos de entrenamiento: el modelo conserva los pesos comprimidos del base y los ajustes de generacion originales. Si se documenta el soporte de etiquetas think para razonamiento y dos modos operativos: thinking activado o desactivado (enable_thinking), y un parametro preserve_thinking pensado para tareas de uso de herramientas y agentes de codigo. En cuanto a decodificacion, se usan parámetros de muestreo (temperature, top_p, top_k) sin mencionar decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat heredada del base.
- Modo de razonamiento opcional mediante etiquetas think (enable_thinking); puede desactivarse para respuestas rapidas.
- Resolucion de tareas factuales, de codigo Python y de matematicas, evaluadas en la model card.
- Soporte de uso de herramientas y flujos agente/de codigo (con preserve_thinking=True para multi-turno).
- Configuraciones de generacion diferenciadas: modo agente (temperature 1,0, top_p 0,95, hasta 65.536 tokens nuevos) y modo razonamiento/chat (temperature 0,6, top_p 0,95, hasta 131.072 tokens nuevos).
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno usando la plantilla de chat del base y una ventana de generacion configurable, con modo no-thinking para respuestas breves y modo thinking para consultas complejas.
- Asistentes de codigo en pipelines de desarrollo: soporta flujos agente con tool calling y preserve_thinking=True, util en bucles de edicion de codigo iterativa con hasta 65.536 tokens nuevos.
- Automatizacion de oficina y agentes multi-paso: los ajustes recomendados para tareas agente son aplicables a resumes, extraccion de datos y coordinacion de herramientas.
- Despliegue en entornos con VRAM limitada: al ocupar 6,78 GB en BF16 (frente a 8,34 GB del base) y necesitar aproximadamente 7 GB con cache KV, es viable en GPU de 12-16 GB.
- Evaluacion comparativa de tecnicas de compresion: los scorecards incluidos permiten reproducir y comparar el modelo base frente a la version comprimida en perplejidad y QA.
- Generacion de documentacion y respuesta a preguntas: util en tareas de chat general con etiquetas think desactivadas para reducir latencia.

## Benchmarks y rendimiento

La model card reporta resultados de QA con decodificacion greedy (temperature 0,0), con topes de 128 tokens nuevos en Factual (12 prompts), 224 en Python (10 prompts) y 320 en Math (10 prompts). Un prompt solo cuenta como aprobado si la respuesta es correcta y sin bucle de repeticion.

| Modelo | Parametros | Tamano BF16 | Cosmo PPL | Code+Math PPL | Chat-Val PPL | Factual /12 | Python /10 | Math /10 | Total /32 | Loops /32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B nativo | 4,170 B | 8,34 GB | 19,17 | 8,13 | 16,71 | 12/12 | 10/10 | 8/10 | 30/32 | 0/32 |
| Eidos-Mini-Dense | 3,389 B | 6,78 GB | 18,92 | 6,88 | 12,38 | 11/12 | 10/10 | 7/10 | 28/32 | 0/32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB para los pesos BF16 (6,78 GB de tensores) mas la cache KV.
- GPU recomendadas: GPU de 12-16 GB o superiores (por ejemplo, RTX 4090 de 24 GB o tarjetas de 16 GB); no se indican datos specificos para A100, H100 u otras.
- Cabe en GPU consumer: si, en tarjetas con al menos 12 GB de VRAM (RTX 3060 12GB, RTX 4070 Ti, RTX 4090, etc.), suponiendo un contexto moderado.
- Opciones de despliegue: la model card indicada que el checkpoint es un archivo PyTorch personalizado y no un AutoModel de Transformers; la ejecucion requiere las definiciones de modulo de modeling_eidos_mini.py y el codigo del modelo base Nanbeige4.3-3B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Nanbeige4.3-3B (base) | 4,170 B | no disponible (mismo base) | 30/32 QA, PPL 19,17 / 8,13 / 16,71 | no indicada en la informacion disponible | Hugging Face |
| Eidos-Mini-Dense | 3,389 B | no disponible; hasta 131.072 tokens nuevos en generacion | 28/32 QA, PPL 18,92 / 6,88 / 12,38 | Apache 2.0 | Hugging Face |

No se dispone de modelos comparables externos en la informacion proporcionada; la unica comparativa disponible es frente al modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion: presente como en cualquier modelo generativo; la model card evalua la correccion en QA y muestra una perdida de 2 puntos en total (28/32 frente a 30/32 del base).
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Idiomas soportados: no disponibles; la model card no declara que idiomas soporta, por lo que no se garantiza buen rendimiento fuera del probable ingles/otro idioma del base.
- Licencia: Apache 2.0 permite uso comercial; sin embargo, la model card no aclara si existen restricciones heredadas del modelo base (la licencia del base no figura en la informacion).
- Compatibilidad: el checkpoint es un formato PyTorch propio y no un AutoModel de Transformers; requiere codigo personalizado y la definicion del modelo base, lo que complica su integracion en stacks estandar.
- Requiere confiar en codigo remoto (trust_remote_code=True) para el tokenizador y el modelo.
- Documentacion limitada: la model card indica que usa los mismos ajustes que el base, pero no detalla la arquitectura ni el proceso de compresion.
- Adopcion muy baja: 0 descargas y 1 like en el momento de la consulta; no hay comunidad ni validacion externa.
- No se especifica la longitud de contexto soportada, solo topes de tokens nuevos en generacion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/theycallmenerdyy/Eidos-Mini
- Repositorio alternativo mencionado en la model card: https://huggingface.co/theycallmenerdyy/Eidos-Mini-Dense
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B (revision 2840e39d4ab7)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
