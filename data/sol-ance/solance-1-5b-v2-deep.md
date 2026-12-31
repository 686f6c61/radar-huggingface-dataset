# Sol-ance/solance-1.5b-v2-deep

## Resumen

solance-1.5b-v2-deep es un modelo de lenguaje de 1.543.714.304 parametros (aproximadamente 1,54 mil millones) publicado por el usuario Sol-ance en Hugging Face. Los metadatos del Hub lo etiquetan con la arquitectura qwen2 y el formato safetensors, lo que indica que se trata de un transformer decoder-only de la familia Qwen2, probablemente un ajuste fino o una variante derivada de un modelo base de ese linaje.

El modelo ocupa 3,1 GB en el repositorio, un tamano coherente con pesos en precision de 16 bits para 1,54 mil millones de parametros. No se dispone de informacion sobre el pipeline, la licencia, los idiomas soportados ni la model card en los datos proporcionados, y el repositorio registra 0 descargas y 1 like en el momento de la consulta.

Su relevancia practica radica en el perfil de despliegue: con 1,54 mil millones de parametros y arquitectura Qwen2, es candidato a ejecutarse en GPU de consumo y en CPU mediante cuantizacion, aunque la ausencia de documentacion publica limita la evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only, segun tags del Hub) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos del Hub identifican la arquitectura como qwen2, es decir, un transformer decoder-only con atencion causal, el mismo diseno empleado por la familia Qwen2 de Alibaba. El recuento de parametros (1.543.714.304) es consistente con un modelo denso de escala 1,5B. No se ha publicado informacion sobre el numero de capas, dimensiones de atencion, cabezas, ni sobre si se empleo atencion con sliding window o GQA.

No hay datos disponibles sobre el proceso de entrenamiento: ni volumen de tokens, ni composicion del dataset, ni si hubo ajuste supervisado, RLHF o DPO. Tampoco consta ninguna innovacion tecnica declarada (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.). El nombre del repositorio incluye el sufijo "deep", pero no se documenta a que se refiere.

## Capacidades

- Generacion de texto autoregresiva, inferida de la arquitectura qwen2; no hay evaluacion publicada que la confirme.
- Razonamiento, codigo y matematicas: no disponible, sin benchmarks ni model card que lo acrediten.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: no consta que el modelo las utilice.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 1,54B de parametros y pesos safetensors, el modelo puede cargarse en una GPU de consumo para experimentar con generacion de texto en entornos de desarrollo, siempre que se valide su calidad antes de cualquier uso real.
- Evaluacion comparativa de ajustes finos: util como punto de partida para medir, frente a un Qwen2 base, si el ajuste de Sol-ance mejora tareas concretas en un banco de pruebas propio.
- Inferencia en equipos sin GPU dedicada: al ser un modelo de escala 1,5B, puede ejecutarse en CPU tras convertirlo a GGUF y cuantizarlo, aunque el autor no publica versiones cuantizadas.
- Base para ajuste fino adicional (LoRA/QLoRA): su tamano permite entrenar adaptadores en una unica GPU de 16-24 GB, si la licencia lo permite (no disponible).
- Experimentacion academica con arquitecturas Qwen2: sirve para estudiar el comportamiento de variantes de 1,5B en tareas de generacion y analizar diferencias respecto al modelo original.
- Integracion en pipelines de generacion de texto de bajo coste: solo tras validar manualmente la salida, dado que no hay benchmarks ni documentacion de entrenamiento que garanticen fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 4-6 GB en total segun longitud de contexto).
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 1,6-2 GB; con 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores en fp16, y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con arquitecturas qwen2, aunque el repositorio solo distribuye safetensors y no incluye GGUF; habria que convertir los pesos.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| solance-1.5b-v2-deep | 1,54B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2-1.5B (Alibaba) | 1,54B | 32.768 tokens (segun documentacion publica de Qwen2) | Apache 2.0 (segun documentacion publica) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B (Alibaba) | 1,54B | 32.768 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Hugging Face, ampliamente usado |
| SmolLM2-1.7B (Hugging Face) | 1,7B | 8.192 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Hugging Face |

La comparativa se limita a datos publicos de los modelos de referencia; para solance-1.5b-v2-deep no hay informacion de contexto, licencia ni rendimiento que permita una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, licencia ni idiomas, lo que impide evaluar riesgos legales y de calidad.
- Licencia no disponible: no puede asumirse uso comercial permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion: sin benchmarks ni evaluacion publicada, no hay evidencia de robustez en tareas factuales.
- Sesgos conocidos: no disponible; al desconocerse el dataset de entrenamiento no pueden identificarse sesgos.
- Contexto e idiomas no declarados: no es posible planificar aplicaciones que requieran ventanas largas o soporte multilingue.
- Repositorio sin traccion (0 descargas, 1 like): no hay comunidad que haya validado el modelo, por lo que su fiabilidad en produccion es desconocida.
- El sufijo "deep" del nombre no esta explicado; no debe interpretarse como una capacidad de razonamiento profundo sin evidencia.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ): cualquier despliegue eficiente requiere conversion previa por parte del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Sol-ance/solance-1.5b-v2-deep
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
