# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un ajuste fino del modelo base Qwen/Qwen3-0.6B (aproximadamente 0,6 B de parametros, 751.632.384 segun los metadatos del Hub) desarrollado por reaperdoesntknow, asociado a Convergent Intelligence LLC. El autor lo presenta como un modelo de 0,6 B construido en dos etapas: destilacion de conocimiento desde un profesor de 30 B de tipo Thinking (Qwen3-30B-A3B-Thinking-2507) para establecer un esqueleto de razonamiento estructurado, seguida de un SFT sobre datos de instrucciones legales. La tesis del autor es ensenar primero "como razonar" (destilacion) y despues "sobre que razonar" (SFT legal).

La relevancia practica del modelo es su huella: el autor declara una compresion de 50x respecto al profesor, menos de 500 MB en cuantizacion y capacidad de ejecucion en un telefono. Esto lo situa en la categoria de modelos para edge y entornos con recursos muy limitados, con licencia Apache 2.0 y formato safetensors compatible con transformers. El contexto de entrenamiento declarado es de solo 1024 tokens, y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6 B segun el autor) |
| Parametros activos | No aplica (modelo denso; el profesor era MoE con ~3 B activos) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | No disponible (el autor menciona <500 MB cuantizado sin especificar esquema) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers; repo de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer causal denso con RoPE y GQA. La etapa 1 es una destilacion de conocimiento desde Qwen3-30B-A3B-Thinking-2507 (MoE de 30 B totales y ~3 B activos, variante Thinking) sobre 6.122 muestras de chain-of-thought STEM en 12 dominios (fisica 2.254, algebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matematicas 576, ingenieria 574, mecanica clasica 343, mecanica teorica 307, calculo avanzado 268, fisica moderna 177, fisiologia 114 y biologia molecular 71), con semilla 42 y particion 95/5. La funcion de perdida combina cross-entropy ponderada por prueba (55 %, con peso 2,5x sobre tokens de derivacion que decae a 1,5x) y divergencia KL de destilacion (45 %, T=2,0 escalada por T²). Hiperparametros: 1 epoca, 5.815 muestras, batch efectivo 8, LR 1,5e-5 a 1e-6 coseno, bf16.

La etapa 2 aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct, con formato de instruccion/respuesta, 1 epoca, batch efectivo 8, LR 5e-6 (mas bajo para preservar el backbone), gradient checkpointing y bf16. El autor justifica el orden por la isomorfia estructural entre razonamiento legal y matematico (identificacion de premisas, encadenamiento logico, tratamiento de excepciones). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento paso a paso en formato de derivacion rigurosa (chain-of-thought).
- Razonamiento matematico y STEM en los 12 dominios del dataset de destilacion.
- Instrucciones y analisis en dominio legal (formato Instruction/Response).
- Formato conversacional basico; no se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso con herramientas.
- Capacidades multilingues: solo ingles declarado.
- No se declara vision, audio ni modo thinking explicito con etiquetas think; el razonamiento se induce mediante el formato de derivacion del prompt.

## Casos de uso

- Tutoria STEM en dispositivos moviles: el modelo cabe en menos de 500 MB cuantizado y puede generar derivaciones paso a paso de problemas de fisica o calculo en un telefono, util para entornos sin conectividad.
- Asistencia legal de primer nivel en ingles: con el formato Instruction/Response puede redactar explicaciones sobre conceptos juridicos basicos (por ejemplo, diferencias entre felony y misdemeanor) en herramientas de consulta offline.
- Generacion de explicaciones educativas en pipelines de bajo coste: al ser un modelo de 0,6 B, permite servir respuestas de razonamiento en CPU o GPU de gama baja con latencia baja.
- Prototipado de asistentes de estudio: integrable via transformers en cuadernos o scripts para generar resoluciones de ejercicios con estructura Proof/Final Answer.
- Filtrado y clasificacion de consultas tecnicas: su backbone STEM permite etiquetar o resumir preguntas de fisica, matematicas e ingenieria en pipelines de preprocesado.
- Investigacion sobre destilacion: sirve como caso reproducible de destilacion Thinking-a-denso con perdida ponderada por prueba, util para experimentos academicos sobre transferencia de razonamiento a modelos pequenos.
- Despliegue en edge con requisitos de privacidad: al ejecutarse localmente y sin dependencias de red, es adecuado para entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,5 GB en bf16 (coincide con el tamano del repo); menos de 500 MB segun el autor en cuantizacion (esquema no especificado).
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM para bf16; ejecucion viable en CPU y en telefonos segun el autor.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en Apple Silicon via MPS.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference y endpoints compatibles segun los tags del Hub; llama.cpp/Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 0,6 B | 1024 (entrenamiento) | Apache 2.0 | Destilado de profesor Thinking 30B-A3B + SFT legal; solo ingles |
| Qwen/Qwen3-0.6B (base) | 0,6 B | No disponible en la informacion | Apache 2.0 | Modelo base oficial; multilingue segun Qwen |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30 B totales, ~3 B activos | No disponible en la informacion | Apache 2.0 | MoE Thinking; 50x mas grande que el estudiante |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas alternativas.

## Limitaciones y advertencias

- Contexto de entrenamiento de solo 1024 tokens: inadecuado para conversaciones largas o documentos extensos.
- Solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion elevado por el tamano (0,6 B) y por el dominio legal, donde errores factuales pueden tener consecuencias graves.
- El SFT legal procede de un unico dataset (Lawyer-Instruct); posible sobreajuste a su estilo y sesgos.
- No se declara soporte de tool calling ni de agentes; no asumir capacidades de funcionamiento autonomo.
- La cuantizacion mencionada (<500 MB) no especifica esquema ni perdida de calidad asociada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que deben verificarse.
- No hay benchmarks publicados que respalden las afirmaciones de calidad del autor.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
