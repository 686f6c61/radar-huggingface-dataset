# nile-academy/smollm3-3b-gguf

## Resumen

smollm3-3b-gguf es un espejo de artefactos en formato GGUF del modelo SmolLM3-3B, desarrollado originalmente por el equipo SmolLM de Hugging Face y publicado el 8 de julio de 2025. El repositorio lo mantiene nile-academy como parte de la biblioteca de modelos Wekala, que distribuye conversiones de formato y espejos de artefactos sin entrenamiento adicional. El modelo base es un transformer decoder-only de 3.075.098.624 parametros totales, publicado bajo licencia Apache 2.0.

El modelo resuelve el problema de disponer de un LLM pequeno con capacidades de razonamiento en dos modos (pensamiento y no pensamiento), soporte de function calling y un rendimiento notable en tareas de instrucciones para su tamano. Su relevancia actual radica en que ocupa el segmento de 3B parametros, donde la eficiencia de memoria y la posibilidad de ejecucion en hardware de consumo son criticas, manteniendo a la vez un BFCL del 92,3% en modo no pensamiento segun los datos del publicador original.

Este repositorio concreto incluye una cuantizacion Q4_K_M (1,915 GB) y una referencia en precision original BF16 en formato GGUF (6,158 GB), ademas del checkpoint BF16 original completo (6.150.235.008 bytes en tensores). No se ha realizado ningun ajuste fino adicional sobre los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del modelo base SmolLM3-3B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (1,915 GB); referencia BF16 en GGUF (6,158 GB); el autor menciona Q8_0, Q6_K y Q5_K_M como opciones de comparacion, pero no se listan como archivos del repositorio |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado y BF16 de referencia); safetensors en el checkpoint original |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base SmolLM3-3B mas alla de que se trata de un transformer decoder-only de 3B parametros. El repositorio nile-academy/smollm3-3b-gguf no aporta datos sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones tecnicas como atencion lineal o decodificacion especulativa.

Lo que si se documenta es el proceso de conversion: el repositorio preserva el checkpoint BF16 original copiado de HuggingFaceTB/SmolLM3-3B en la revision fijada `a07cc9a04f16550a088caea529712d1d335b0ac1`, con un total de 6.150.235.008 bytes en tensores originales. La conversion a GGUF se realizo sin entrenamiento adicional, y el autor advierte explicitamente que la fidelidad de la conversion GGUF, los perfiles de ejecucion y el ajuste sostenido al dispositivo son puertas de calificacion separadas que no implican ninguna garantia de conversion sin perdida. El modelo base soporta dos modos de operacion (pensamiento y no pensamiento), segun los benchmarks reportados.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, con puntuaciones reportadas de IFEval del 76,7% en modo no pensamiento y 71,2% en modo pensamiento.
- Function calling y tool calling, con un BFCL del 92,3% en modo no pensamiento y 88,8% en modo pensamiento segun el publicador original.
- Modo de razonamiento explicito (thinking) y modo directo (non-thinking), seleccionables.
- Conocimiento multilingue global, con un GlobalMMLU reportado del 53,5% en modo no pensamiento.
- Capacidades conversacionales multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre capacidades de vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales ligeros en produccion: el modelo de 3B parametros en Q4_K_M ocupa 1,915 GB, lo que permite desplegarlo en instancias con poca VRAM y gestionar conversaciones multi-turno con un coste de inferencia bajo.
- Integracion en pipelines de function calling: el BFCL del 92,3% en modo no pensamiento lo hace adecuado para tareas de enrutamiento de herramientas y llamadas a APIs estructuradas donde la latencia importa y no se requiere razonamiento extendido.
- Razonamiento con modo pensamiento en tareas de analisis: para consultas que requieren pasos intermedios, se puede activar el modo thinking y aceptar mayor latencia a cambio de mayor precision en instrucciones complejas.
- Procesamiento de texto en el borde (edge computing): la cuantizacion Q4_K_M y la referencia BF16 en GGUF permiten ejecucion en CPU o GPU de consumo mediante llama.cpp u Ollama, util para prototipos y entornos sin infraestructura dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tanto Q4_K_M como BF16 de referencia, lo que facilita campanas de evaluacion pareada para medir la perdida de calidad por cuantizacion en tareas de instrucciones, conocimiento, matematicas y multilingue.
- Fine-tuning ligero sobre el checkpoint original: el BF16 original preservado en el repositorio sirve como punto de partida para ajustes especificos de dominio sin depender de la disponibilidad del repositorio upstream.
- Generacion de contenido multilingue: con un GlobalMMLU del 53,5%, es util para tareas de generacion y resumen en varios idiomas, aunque con precision limitada en conocimiento factual.

## Benchmarks y rendimiento

Los datos siguientes son puntuaciones reportadas por el publicador original sobre el modelo fuente, no mediciones de Wekala sobre los archivos cuantizados. El harness, la precision, los ajustes de razonamiento y las versiones de tarea difieren, por lo que no deben tratarse como una clasificacion normalizada entre modelos.

| Benchmark | Puntuacion (%) | Modo |
|---|---:|---|
| IFEval | 76,7 | no pensamiento |
| BFCL | 92,3 | no pensamiento |
| GlobalMMLU | 53,5 | no pensamiento |
| IFEval | 71,2 | pensamiento |
| BFCL | 88,8 | pensamiento |

No se han publicado resultados de benchmarks especificos para los archivos cuantizados Q4_K_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB solo para los pesos en Q4_K_M; hay que anadir el estado de contexto, buffers de trabajo y margen del driver, por lo que el uso real de RAM/VRAM es superior al tamano del archivo.
- Referencia BF16 en GGUF: 6,158 GB solo de pesos, sin techo de elegibilidad de 8 GB segun el autor.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. El autor senala que CPU y CUDA son backends de ejecucion para el mismo archivo de pesos, no modelos separados.
- Cabe en GPU de consumo: la cuantizacion Q4_K_M esta pensada para ese segmento, pero el autor advierte que la operacion sostenida en 8 GB de VRAM requiere perfiles medidos propios y no esta calificada todavia.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y Ollama; el tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. El autor no incluye una tabla comparativa frente a alternativas de la misma categoria, y no se han facilitado mediciones propias de Wekala sobre estos archivos. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- La calificacion amplia de calidad de cuantizacion de Wekala figura como "not qualified": no se hace ninguna afirmacion general de "sin perdida significativa de calidad". Antes de recomendar el modelo, el autor exige una evaluacion pareada entre referencia y variante en tareas de instrucciones, conocimiento, matematicas, multilingue/arabe y herramientas.
- El ajuste al dispositivo es una puerta separada: el tamano de los pesos excluye el estado de contexto, los buffers de trabajo y el margen del driver. La operacion sostenida en 8 GB de VRAM y en movil/navegador requiere perfiles medidos propios.
- El modelo puede producir salidas incorrectas o inseguras. Las llamadas a herramientas son propuestas sujetas a los permisos de la aplicacion consumidora y a la admision del controlador.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni limitaciones de idioma especificas en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el repositorio no concede derechos sobre el SDK de Wekala.
- El repositorio es un espejo o conversion de formato sin entrenamiento adicional; la calidad final depende del modelo base original y de la fidelidad de la conversion GGUF.
- No se garantiza una conversion sin perdida ni la calidad de los pesos dequantizados QAT/Q4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nile-academy/smollm3-3b-gguf
- Modelo base original: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Revision fijada del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B/tree/a07cc9a04f16550a088caea529712d1d335b0ac1
- Model card original del publicador: https://huggingface.co/HuggingFaceTB/SmolLM3-3B/blob/a07cc9a04f16550a088caea529712d1d335b0ac1/README.md
- Blog de publicacion de SmolLM3: https://huggingface.co/blog/smollm3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checkpoint BF16 original preservado: https://huggingface.co/nile-academy/smollm3-3b-gguf/tree/main/original/a07cc9a04f16550a088caea529712d1d335b0ac1
