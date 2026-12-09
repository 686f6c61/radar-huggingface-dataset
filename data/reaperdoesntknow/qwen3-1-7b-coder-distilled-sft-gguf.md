# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-1.7B-Coder-Distilled-SFT, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un modelo de 1.700 millones de parametros construido en dos etapas sobre la base de Qwen/Qwen3-1.7B: primero mediante destilacion de conocimiento desde el modelo profesor Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de razonamiento STEM con cadena de pensamiento, y despues mediante un ajuste supervisado (SFT) sobre aproximadamente 54.607 pares de inferencia logica proposicional del dataset KonstantinDob/logic_inference_dataset.

El objetivo del modelo es trasladar patrones de descomposicion estructurada (logica secuencial, seguimiento de estado y razonamiento composicional) desde un modelo profesor mucho mayor hacia un modelo pequeno desplegable en entornos de borde. El resultado es un modelo de razonamiento logico y STEM que ocupa aproximadamente 1,2 GB en cuantizacion Q4_K_M, lo que lo hace apto para moviles, dispositivos integrados y equipos de escritorio sin GPU dedicada.

Esta version GGUF esta pensada para su uso con llama.cpp y runtimes compatibles (Ollama, LM Studio), e incluye cuatro niveles de cuantizacion (F16, Q8_0, Q5_K_M y Q4_K_M). La licencia es Apache 2.0 y el unico idioma declarado es el ingles. Es relevante ahora porque demuestra que la destilacion desde un profesor MoE de 30B activos puede producir capacidades de razonamiento logico util en un modelo de menos de 2B parametros, con un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (2,03B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-1.7B y se construye en dos etapas. En la primera, destilacion desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de razonamiento STEM con cadena de pensamiento, empleando una funcion de perdida de entropia cruzada ponderada por prueba (con pesos de 2,5x a 1,5x sobre los tokens de derivacion) combinada con divergencia KL a temperatura T=2,0. El profesor transfiere patrones de descomposicion estructurada a traves del paisaje softmax del alumno. En la segunda etapa, un ajuste supervisado sobre unos 54.607 pares de logica proposicional en formato LOGICINFERENCE, basado en el paper LogicInference de Santiago Ontanon (Google Research), entrena al modelo para realizar la inferencia primero y concluir despues.

La model card menciona fundamentos matematicos propios del autor (Calculo de Discrepancias y Destilacion Topologica de Conocimiento) que, segun el autor, quedan codificados en los pesos y se preservan tras la cuantizacion. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las cifras de las dos etapas. No se especifica si hubo RLHF o DPO adicional.

## Capacidades

- Razonamiento logico proposicional: inferencia paso a paso antes de la conclusion, siguiendo el formato LOGICINFERENCE.
- Razonamiento STEM estructurado: derivaciones matematicas y fisicas con cadena de pensamiento.
- Descomposicion de problemas en pasos secuenciales y seguimiento de estado, heredados del profesor Coder.
- Generacion de texto conversacional e instrucciones en ingles.
- Soporte de tool calling / function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: no declarado explicitamente; el razonamiento multi-paso esta limitado por la capacidad del modelo.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: modo de razonamiento estructurado con formato de derivacion ("Proof:") y formato de instruccion ("### Instruction: ... ### Response:").

## Casos de uso

- Verificacion de argumentos logicos en herramientas educativas: el modelo evalua silogismos y argumentos proposicionales paso a paso, adecuado por su entrenamiento especifico en inferencia logica.
- Tutoria de matematicas y fisica en entornos sin conexion: genera derivaciones estructuradas en un dispositivo de borde con Q4_K_M (~1,2 GB), sin depender de la nube.
- Filtrado y clasificacion de razonamientos en pipelines de datos: puede etiquetar la validez de cadenas de inferencia en corpus de entrenamiento, gracias a su formato de respuesta controlado.
- Asistente de logica en IDE o editor: integrado via llama.cpp u Ollama, resuelve consultas de logica proposicional durante la sesion de desarrollo.
- Prototipado rapido de agentes de razonamiento: su tamano permite ejecutar varias instancias en paralelo en una sola GPU de consumo para experimentar con cadenas de pensamiento.
- Educacion STEM en dispositivos moviles: con Q4_K_M y llama.cpp movil, ofrece explicaciones paso a paso de problemas de fisica y matematicas sin latencia de red.
- Generacion de explicaciones didacticas de demostraciones: transforma premisas en derivaciones legibles para material docente, siempre con verificacion humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,8 GB en F16, ~2,1 GB en Q8_0, ~1,4 GB en Q5_K_M, ~1,2 GB en Q4_K_M (mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (CLI y Python via llama-cpp-python), Ollama, LM Studio y runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 2B en Q4_K_M, la inferencia en CPU es viable y en GPU de consumo es de baja latencia, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF | 2,03B | no disponible | Apache 2.0 | GGUF | Destilado de Qwen3-Coder-30B-A3B + SFT en logica |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base original, sin destilacion ni SFT especifico |
| Qwen3-1.7B-Coder-Distilled-SFT | 2,03B | no disponible | Apache 2.0 | safetensors | Version completa en precision original del mismo autor |

## Limitaciones y advertencias

- Modelo de 1,7B: capacidad limitada para inferencias multi-paso con muchos cuantificadores; puede fallar en problemas complejos.
- No es un generador de codigo pese a provenir de un profesor Coder; no debe usarse como sustituto de modelos de codigo.
- No es un verificador formal de pruebas; sus salidas deben verificarse siempre.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente fuera del dominio logico/STEM.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado.
- La model card no documenta sesgos especificos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion.
- Los ejemplos de la model card usan contexto de 1024 tokens; la longitud de contexto real no esta declarada.
- La cuantizacion Q4_K_M puede degradar ligeramente la precision en derivaciones largas frente a F16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Etapa 1 (solo destilacion): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Modelo relacionado (profesor Instruct + SFT legal): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
