# tjarvis91/Q-CmdSafe-50M-Sovereign

## Resumen

Q-CmdSafe-50M-Sovereign es un checkpoint de investigacion archivado de unos 50 millones de parametros, desarrollado por tjarvis91 (JE Horizon LLC) y afinado a partir de `tjarvis91/qovaryx-50m-scratch-base`. Su tarea prevista es la clasificacion de comandos propuestos en un flujo de "allow", "refuse" o "confirmation" (command triage), es decir, decidir si una orden debe permitirse, rechazarse o requerir confirmacion del operador.

El modelo emplea un decodificador propio denominado Qovaryx, con anchura de 512, 12 capas y vocabulario de 32.000 tokens, segun el `config.json` descrito en la model card. No es un release estandar de Transformers: el cargador historico importa `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio.

Su relevancia actual es limitada y de caracter documental: el autor lo declara explicitamente como artefacto de investigacion exploratoria archivado, que no se ejecuta en ninguna aplicacion distribuida. La evaluacion publicada se limita a un fixture interno de 60 filas con 60 aciertos, lo que arroja un intervalo de confianza binomial de Clopper-Pearson al 95 % de [0,940, 1,000], sin ninguna garantia de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador Qovaryx custom (decoder-only), anchura 512, 12 capas |
| Parametros totales | ~50M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`) |
| Vocabulario | 32.000 tokens (`tokenizer.json` propio) |
| Libreria | pytorch (no compatible con `AutoModel` de Transformers) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | tjarvis91/qovaryx-50m-scratch-base (finetune) |
| Descargas / likes | 117 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only propio de la familia Qovaryx, con anchura 512, 12 capas y vocabulario de 32.000 tokens, segun la configuracion del checkpoint. El autor advierte que el modelo base publico con nombre similar (`qovaryx-50m-scratch-base`) es un artefacto distinto inicializado aleatoriamente y que ni su vocabulario ni sus pesos son intercambiables con este release, por lo que deben usarse conjuntamente el `config.json` y el `tokenizer.json` del propio repositorio.

No se publican en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal, etc.). El checkpoint se distribuye con un `release.json` que actua como recibo historico de la release, pero su contenido no detalla el proceso de entrenamiento.

## Capacidades

- Generacion de texto en ingles orientada a una unica tarea: clasificar un comando propuesto en una de tres categorias (permitir, rechazar o pedir confirmacion).
- Clasificacion de texto estructurado (command triage) como tarea especializada.
- Inferencia local: el modelo esta etiquetado como `local-inference`.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente multi-paso documentadas.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- No es un modelo de proposito general ni un asistente conversacional.

## Casos de uso

- Filtrado previo de comandos de shell en un pipeline interno: el modelo recibe el comando como texto y devuelve una etiqueta de triage que alimentaria una capa determinista de allowlist posterior. Es adecuado unicamente como prototipo de investigacion por su tamano reducido (~50M) y su foco en la tarea.
- Clasificacion de solicitudes de operadores en un panel de administracion: se usaria para enrutar peticiones hacia revision automatica o aprobacion manual. La salida nunca debe ser la unica autoridad; el autor insiste en aplicar allowlists deterministas y controles de privilegios.
- Experimentacion academica con decodificadores pequenos personalizados: sirve como ejemplo de checkpoint de 50M con arquitectura y tokenizador propios para estudiar tecnicas de ajuste fino en tareas de clasificacion.
- Evaluacion comparativa de clasificadores de riesgo en entornos de investigacion: puede incluirse como linea base de un estudio sobre triage de comandos, siempre que se documente que la evaluacion publicada es de n=60 filas internas.
- Prototipo de "human-in-the-loop" para confirmacion de acciones: el modelo emitiria la etiqueta "confirmation" y el sistema elevaria la decision a un operador humano antes de ejecutar. Encaja por su naturaleza de tres clases y su ejecucion local.
- Referencia para auditoria de artefactos archivados: util para estudiar como se documentan checkpoints de investigacion con recibos de release y limitaciones explicitas, dentro de proyectos de gestion de modelos.

## Benchmarks y rendimiento

La unica evaluacion publicada es un fixture interno de 60 filas (n = 60) con metrica `json_content`, donde el checkout historico registra 60/60 aciertos (`mean = 1.000`). El autor aclara que el `ci_lower = 1.0` del bootstrap de varianza cero es degenerado y debe sustituirse por el intervalo exacto de Clopper-Pearson al 95 %, que es [0,940, 1,000].

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La puntuacion descrita no debe interpretarse como precision general ni como rendimiento en entornos reales, y no implica ninguna capacidad de prediccion financiera.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,2 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer, incluso en CPU y en GPU integradas.
- GPU recomendadas: no se especifica ninguna; dado el tamano (~50M), cualquier tarjeta consumer moderna (RTX 3060 o superior) es sobrada.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con al menos 1 GB de VRAM disponible.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, ya que requiere el paquete fuente `bleeding_edge.model.decoder` (no incluido) para cargar `FinanceDecoder` y `DecoderConfig`. El runtime compilado de Q-Office-Suite no sustituye a esa instalacion desde fuente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-CmdSafe-50M-Sovereign | ~50M | No disponible | 60/60 en fixture interno n=60 (IC 95 % [0,940, 1,000]) | Apache-2.0 | Hugging Face, requiere codigo fuente externo para cargar |
| Q-Triage-50M-Sovereign | ~50M | No disponible | No disponible | Apache-2.0 | Hugging Face (misma suite) |
| Q-ToolCall-50M-Sovereign | ~50M | No disponible | No disponible | Apache-2.0 | Hugging Face (misma suite) |
| Q-Coder-50M-Sovereign | ~50M | No disponible | No disponible | Apache-2.0 | Hugging Face (misma suite) |

Las alternativas mas cercanas son los demas checkpoints de la misma suite Q-50M Sovereign Specialist (10 checkpoints). No se dispone de informacion de modelos comparables fuera de esta familia.

## Limitaciones y advertencias

- Artefacto de investigacion archivado: el autor indica que no se ejecuta en ninguna aplicacion distribuida y que la aplicacion actual Qovaryx 3.1.22.0 es un rebalanceador de carteras ETF determinista, no basado en IA.
- No es un limite de seguridad: la model card advierte explicitamente que el modelo no constituye una frontera de seguridad; deben aplicarse allowlists deterministas, controles de privilegios y aprobacion del operador antes de ejecutar cualquier comando.
- Evaluacion muy limitada: 60 filas internas no permiten afirmar rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos o flujos desplegados.
- Sin garantia de generalizacion ni de preparacion para produccion.
- Clasificacion distinta de senal de trading: la salida no constituye una senal de inversion ni una recomendacion financiera.
- Idioma: solo ingles declarado; sin soporte multilingue documentado.
- Riesgo de alucinacion: no documentado en la informacion disponible, aunque al tratarse de un decodificador de 50M sin evaluacion externa debe asumirse riesgo alto de salidas no fiables.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Compatibilidad: no funciona como `AutoModel` de Transformers; requiere el paquete fuente `bleeding_edge.model.decoder` que no esta en el repositorio.
- Intercambiabilidad: el modelo base publico `qovaryx-50m-scratch-base` no comparte vocabulario ni pesos con este checkpoint.
- Licencia: Apache-2.0 segun los metadatos, pero el autor aclara que esta declaracion no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento historico, componente de runtime o dependencia aguas abajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign/tree/262787ca162a7e616d2a08ce7af141aa875ee04e
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Coleccion de investigacion JE Horizon: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Suite completa (Q-RAG): https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign
- Suite completa (Q-Triage): https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign
- Suite completa (Q-DocCite): https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign
- Suite completa (Q-Invoice): https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign
- Suite completa (Q-ToolCall): https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign
- Suite completa (Q-Meeting): https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign
- Suite completa (Q-FinCite): https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign
- Suite completa (Q-SheetExtract): https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign
- Suite completa (Q-Coder): https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- Aplicacion Qovaryx: https://jehorizon.com/qovaryx/
- Metodologia de Qovaryx: https://jehorizon.com/qovaryx/methodology/
- Articulos de investigacion JE Horizon: https://jehorizon.com/research/
- Repositorio de resumenes y citas: https://github.com/jarvist0254/research
- Notas de investigacion Qovaryx: https://github.com/thron-j/qovaryx-ai-research
- Registro de superficies canonicas: https://jehorizon.com/status/
- Informacion de la empresa: https://jehorizon.com/llms.txt
