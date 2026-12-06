# Outlier-Ai/QwQ-32B-MLX-4bit

## Resumen

QwQ-32B (MLX 4-bit) es una cuantizacion en 4 bits del modelo Qwen/QwQ-32B, publicada por Outlier-Ai para su ejecucion local en Apple Silicon mediante el framework MLX. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 32.763.876.352 parametros (32,8 mil millones) especializado en razonamiento con cadena de pensamiento (chain-of-thought). Esta version reduce el peso del repositorio a 18,4 GB y lo empaqueta en formato safetensors compatible con mlx-lm, lo que permite ejecutarlo en Macs con chip M1, M2, M3 o M4 sin conexion a la nube.

El interes de esta conversion es practico: el modelo original en precision completa requiere aproximadamente 65 GB de memoria solo para los pesos, algo inviable en la mayoria de equipos de consumo. La cuantizacion a 4 bits rebaja esa cifra a alrededor de 18 GB, lo que la hace accesible en configuraciones de Mac con 32 GB de memoria unificada o superiores. El modelo conserva la licencia Apache 2.0 del original y mantiene el soporte para 15 idiomas, incluido el castellano.

Conviene senalar que Outlier-Ai no es el autor del modelo: solo realiza la conversion. La model card indica explicitamente que este modelo no se distribuye dentro de la aplicacion Outlier y que las cifras mencionadas provienen de experimentos internos, no de pruebas de lanzamiento. El modelo base QwQ-32B destaca por su rendimiento en tareas de matematicas y logica, con un modo de razonamiento explicito mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decodificador autoregresivo con modo de razonamiento |
| Parametros totales | 32.763.876.352 (32,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base QwQ-32B soporta contexto largo, pero la cifra no se detalla aqui) |
| Tipos de cuantizacion | 4 bits (unica variante publicada en este repositorio) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base QwQ-32B es un transformer denso de tipo Qwen2 con 32,8 mil millones de parametros, disenado especificamente para razonamiento multi-paso. Genera cadenas de pensamiento explicitas antes de emitir la respuesta final, lo que mejora su desempeno en matematicas, logica y problemas de varios pasos. La model card de esta conversion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo original y no se reproducen aqui.

La innovacion tecnica de esta publicacion no esta en el modelo sino en la conversion: se aplica cuantizacion de 4 bits sobre los pesos originales y se empaqueta en el formato MLX, optimizado para el backend Metal de Apple Silicon. Esto permite aprovechar la memoria unificada de los chips M-series y ejecutar inferencia local con mlx-lm. No se documentan en la informacion disponible detalles sobre el esquema exacto de cuantizacion (por ejemplo, group size o si se usa cuantizacion de las activaciones), ni sobre posibles perdidas de precision respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de plantilla de chat.
- Razonamiento explicito con cadena de pensamiento mediante etiquetas think, adecuado para problemas de logica y matematicas.
- Resolucion de problemas matematicos de varios pasos (los ejemplos de la model card incluyen problemas de ratios, cuadriculas logicas y problemas de encuentro de trenes).
- Razonamiento logico y deductivo (asignacion de atributos, puzzles).
- Soporte multilingue en 15 idiomas, incluidos castellano, portugues, frances, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion totalmente local y offline en macOS sobre Apple Silicon, sin claves de API ni limites de uso.
- Integracion con mlx-lm para generacion por linea de comandos y uso programatico.
- No se documenta en la informacion disponible soporte de tool calling, function calling, vision, audio ni capacidades de agente mas alla del razonamiento multi-paso.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo puede desglosar problemas de algebra, ratios o cinematica paso a paso, mostrando el razonamiento antes de la respuesta, lo que resulta util en entornos educativos o de autoaprendizaje.
- Razonamiento logico y puzzles: adecuado para tareas de deduccion (por ejemplo, asignar mascotas a personas a partir de pistas), donde la cadena de pensamiento explicita ayuda a verificar la conclusion.
- Procesamiento de texto privado en local: al ejecutarse sin nube, permite analizar documentos confidenciales, contratos o notas internas en un Mac sin enviar datos a terceros.
- Prototipado de aplicaciones de razonamiento en macOS: desarrolladores que quieran integrar un modelo de razonamiento en una app nativa pueden usar mlx-lm y este repositorio como dependencia local, sin costes de API.
- Traduccion y generacion multilingue: con soporte para 15 idiomas, puede emplearse para traduccion informal o generacion de contenido en castellano y otras lenguas europeas y asiaticas.
- Educacion y tutoria automatizada: el modo de razonamiento permite explicar el proceso de resolucion, no solo la respuesta, lo que encaja en escenarios de ensenanza asistida.
- Experimentacion e investigacion en cuantizacion: util para estudiar el impacto de la cuantizacion a 4 bits en tareas de razonamiento, comparando con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y advierte que las cifras mencionadas en el texto provienen de experimentos internos no detallados. No se deben extrapolar resultados del modelo base sin verificacion.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 18,4 GB para los pesos en 4 bits, mas overhead de contexto y activaciones; se recomienda un minimo de 24-32 GB de memoria unificada.
- GPU/equipos recomendados: Mac con chip M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra o M4 Pro/Max; los modelos base M1/M2/M3/M4 con 16 GB probablemente no sean suficientes para contexto amplio.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente; no esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (linea de comandos y API Python), aplicacion Outlier para macOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwQ-32B-MLX-4bit (este) | 32,8 B | no disponible | safetensors MLX 4-bit | Apache 2.0 | Hugging Face, 95 descargas |
| Qwen/QwQ-32B (original) | 32,8 B | no disponible | safetensors (precision completa) | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (Outlier-Ai) | 7 B | no disponible | safetensors MLX 4-bit | no disponible en la informacion | Hugging Face, 1.932 descargas |
| Outlier-Quick-26B-MLX-4bit (Outlier-Ai) | 26 B | no disponible | safetensors MLX 4-bit | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de la misma familia de conversiones MLX y al original. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad del razonamiento respecto al modelo original en precision completa; no se documenta la magnitud de esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en problemas matematicos o logicos donde el razonamiento intermedio puede contener errores no detectados.
- Sesgos conocidos: no se documentan en la informacion disponible; el modelo hereda los sesgos del dataset de entrenamiento del modelo base.
- Limitaciones de contexto e idioma: aunque se listan 15 idiomas, no se especifica la calidad relativa por idioma; el castellano figura entre los soportados, pero sin evaluacion publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base Qwen/QwQ-32B para condiciones adicionales.
- La model card advierte que este modelo no se distribuye en la aplicacion Outlier y que las cifras citadas provienen de experimentos internos, no de pruebas de lanzamiento.
- Dependencia exclusiva de Apple Silicon y MLX: no es portable a otros backends sin conversion adicional.
- El repositorio tiene muy pocas descargas (95) y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/QwQ-32B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Aplicacion Outlier: https://outlier.host/
- Otras conversiones de Outlier-Ai:
  - https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Libreria mlx-lm: no se proporciona enlace directo en la informacion disponible.
