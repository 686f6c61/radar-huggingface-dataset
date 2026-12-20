# sqyhhh/CodeLlama-7b-Instruct-SafeCoder

## Resumen

CodeLlama-7b-Instruct-SafeCoder es un ajuste fino (fine-tuning) del modelo CodeLlama-7b-Instruct-hf de Meta, publicado por el usuario sqyhhh en Hugging Face. Se trata de un checkpoint fusionado en BF16 obtenido tras cinco epocas de entrenamiento con SafeCoder, un procedimiento de alineamiento de seguridad para modelos de generacion de codigo, usando un adaptador LoRA de rango 16 durante 9.595 actualizaciones. El resultado es un modelo de 6.738.546.688 parametros listo para cargar directamente con Transformers sin necesidad de adaptador separado.

El modelo hereda la arquitectura Llama de 7B y la ventana de contexto de CodeLlama, con un valor de RoPE theta de 1.000.000, lo que habilita contextos largos. Su proposito es generar codigo conversacional con un sesgo hacia la seguridad (menos vulnerabilidades CWE), orientado a tareas de asistencia de programacion donde el riesgo de generar codigo inseguro es una preocupacion. El repositorio incluye el tokenizador original de CodeLlama, la plantilla de chat y los ficheros de licencia y politica de uso del modelo base.

La relevancia actual radica en que SafeCoder aborda un problema especifico de los asistentes de codigo: la generacion de patrones vulnerables. Sin embargo, el modelo tiene escasa traccion en el Hub (0 descargas, 0 likes) y su evaluacion publica se limita a la mencion de una ejecucion de CWEval, sin resultados numericos publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama / CodeLlama) |
| Parametros totales | 6.738.546.688 (~6,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma explicita; RoPE theta = 1.000.000 (compatible con contextos largos de CodeLlama) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de codellama/CodeLlama-7b-Instruct-hf, un transformer decoder-only denso de 7B parametros con atencion causal estandar y RoPE. Sobre esa base se aplico un adaptador LoRA de rango 16 durante 9.595 actualizaciones, correspondientes a cinco epocas de entrenamiento con el metodo SafeCoder. Posteriormente, el adaptador se fusiono en los pesos base, dando lugar a un checkpoint BF16 unico que se carga directamente con Transformers.

El valor de RoPE theta se fija en 1.000.000, coherente con la configuracion de CodeLlama para contextos extendidos. La ejecucion de CWEval de SafeCoder utilizo el formato de instruccion Alpaca sin campo de entrada, y la model card advierte que el formato del prompt puede alterar materialmente la salida. El repositorio incluye un manifiesto de checksums que cubre el modelo, el tokenizador y los ficheros de licencia del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y codigo en modo conversacional, heredada de CodeLlama-7b-Instruct.
- Asistencia de programacion: completado, explicacion y correccion de codigo.
- Orientacion a seguridad: el entrenamiento SafeCoder busca reducir la generacion de codigo vulnerable (CWE), evaluado mediante CWEval.
- Razonamiento sobre instrucciones en formato Alpaca (sin campo de entrada) y plantilla de chat original de CodeLlama.
- Contexto largo habilitado por RoPE theta de 1.000.000.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Revision de codigo con enfasis en seguridad: el modelo puede analizar fragmentos de codigo y sugerir correcciones orientadas a evitar patrones CWE, aprovechando el ajuste SafeCoder. Es adecuado porque el entrenamiento se centro precisamente en reducir vulnerabilidades en la salida.
- Generacion de codigo en entornos educativos: como asistente de programacion que prioriza practicas seguras, util en cursos donde se ensena a escribir codigo robusto.
- Prototipado de funciones y scripts: generacion rapida de codigo en Python u otros lenguajes soportados por CodeLlama, con la ventaja de un sesgo hacia la seguridad.
- Integracion en pipelines de revision estatica asistida: el modelo puede proponer parches o alternativas seguras que luego se validan con herramientas como Semgrep o CodeQL.
- Asistencia conversacional de programacion: gracias a la plantilla de chat de CodeLlama Instruct, puede mantener dialogos multi-turno para depurar o explicar codigo.
- Evaluacion comparativa de seguridad de codigo: util como referencia en experimentos que midan la tasa de vulnerabilidades generadas (CWEval) frente a CodeLlama base.
- Generacion de documentacion tecnica y comentarios de codigo: tarea de texto generico soportada por el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una ejecucion de CWEval con el metodo SafeCoder, pero no incluye cifras numericas de rendimiento ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 13,5 GB de pesos, por lo que se recomienda al menos 16 GB de VRAM para cargar el modelo completo.
- En cuantizacion de 8 bits: ~7 GB de VRAM; en 4 bits: ~4 GB (no se publican pesos cuantizados, pero son convertibles con herramientas estandar).
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090 (24 GB) para inferencia en BF16; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion 4/8 bits, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: Transformers (carga directa), text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeLlama-7b-Instruct-SafeCoder | ~6,7B | no disponible (RoPE theta 1M) | Codigo seguro (SafeCoder) | llama2 | Hugging Face, 0 descargas |
| CodeLlama-7b-Instruct-hf | ~6,7B | 16K (CodeLlama) | Codigo general | llama2 | Hugging Face, ampliamente usado |
| CodeLlama-7b-Python | ~6,7B | 16K | Codigo Python | llama2 | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | ~6,7B | 16K | Codigo general | DeepSeek License | Hugging Face |

El modelo se diferencia de CodeLlama-7b-Instruct por el ajuste SafeCoder orientado a seguridad; el resto de caracteristicas tecnicas (tamano, arquitectura, licencia) son equivalentes al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; hereda los sesgos de CodeLlama, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes o soluciones incorrectas; la model card recomienda revisar el codigo generado antes de usarlo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto no se declara explicitamente, aunque RoPE theta de 1.000.000 sugiere soporte de contextos largos.
- Restricciones de licencia: licencia llama2 (Llama 2 Community License), que impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion; consultar LICENSE, Notice y USE_POLICY.md del repositorio.
- Sensibilidad al formato del prompt: la model card advierte que el formato del prompt puede cambiar materialmente la salida; el entrenamiento uso formato Alpaca sin campo de entrada.
- Madurez y soporte: repositorio con 0 descargas y 0 likes, sin resultados de benchmarks publicados; no recomendado para produccion sin evaluacion propia.
- Advertencia de seguridad: el propio nombre "SafeCoder" no garantiza ausencia de vulnerabilidades; validar siempre la salida con herramientas de analisis estatico.

## Enlaces

- Hugging Face: https://huggingface.co/sqyhhh/CodeLlama-7b-Instruct-SafeCoder
- Modelo base: https://huggingface.co/codellama/CodeLlama-7b-Instruct-hf
- Repositorio CodeLlama (Meta): https://github.com/facebookresearch/codellama
- Paper CodeLlama: https://arxiv.org/abs/2308.12950
- Resultado de busqueda web (no relacionado con el modelo): https://theskilledgarden.com/community-garden-start-up-guide-simple-step-by-step-instructions/
