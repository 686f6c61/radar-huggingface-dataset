# superq-halo/gpt-oss-20b-baxbench-b2

## Resumen

gpt-oss-20b-baxbench-b2 es un ajuste fino del modelo gpt-oss-20b de OpenAI (en su version BF16 publicada por Unsloth) realizado por el equipo SuperQ para la competicion White Circle Halo, en la categoria de fine-tuning de gpt-oss. El objetivo del entrenamiento es que el modelo escriba aplicaciones backend en Python que sean a la vez funcionales y seguras, reduciendo la presencia de vulnerabilidades CWE en el codigo generado.

El ajuste se hizo en dos etapas mediante GRPO (Group Relative Policy Optimization) con un esquema de recompensas propio denominado Halo. La primera etapa optimiza recompensas de seguridad, calidad y ausencia de repeticiones; la segunda (esta version, run B2, paso 24) anade pruebas funcionales ejecutadas en un sandbox, de modo que el modelo recibe recompensa solo cuando la aplicacion generada funciona correctamente y, adicionalmente, cuando sus pruebas de seguridad no detectan ningun CWE.

El modelo conserva la arquitectura y el tamano del gpt-oss-20b original: 20.914.757.184 parametros (unos 20,9 mil millones), pesos en safetensors con un repositorio de 41,9 GB, licencia Apache 2.0 y un contexto nativo de 131.072 tokens heredado del modelo base. Es relevante porque demuestra que el RL con recompensas verificables de ejecucion (tests funcionales en sandbox) mejora de forma medible la seguridad del codigo generado sin sacrificar la funcionalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss-20b), con atencion y capas del modelo base |
| Parametros totales | 20.914.757.184 (unos 20,9 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada (el modelo base gpt-oss-20b es MoE con parametros activos reducidos, pero la cifra exacta no se detalla) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; la ficha no la confirma) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Modelo base | unsloth/gpt-oss-20b-BF16 |
| Metodo de ajuste | GRPO en dos etapas (Halo GRPO) |
| Tokens de rollout | 4.096 por rollout durante el entrenamiento |
| Tokens de salida en evaluacion | 16.384 (reasoning effort medium) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer con mezcla de expertos (MoE) desarrollado por OpenAI y publicado con licencia Apache 2.0. Sobre esa base, SuperQ aplico un ajuste fino con GRPO en dos fases. La etapa 1 (publicada como gpt-oss-20b-baxbench-stage1) entrena con recompensas de seguridad White Circle, calidad y penalizacion de repeticiones. La etapa 2, que corresponde a este run B2 en el paso 24, incorpora pruebas funcionales ejecutadas en un sandbox: el modelo recibe recompensa de 1.0 cuando la aplicacion generada funciona correctamente y 0.5 adicional cuando sus pruebas de seguridad no encuentran ningun CWE, combinado con las recompensas White Circle de la etapa anterior.

El conjunto de entrenamiento de la etapa 2 consta de 48 prompts de BaxBench en Python mas 80 prompts generados, con un limite de rollout de 4.096 tokens. La configuracion de generacion declara los tokens de fin de turno 200002, 199999 y 200012. No se detalla en la informacion disponible el volumen total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF/DPO adicional.

## Capacidades

- Generacion de codigo backend en Python orientada a seguridad: el ajuste GRPO penaliza implicitamente la aparicion de CWEs en el codigo generado.
- Razonamiento con modo de esfuerzo configurable (reasoning effort medium en la evaluacion), heredado de gpt-oss-20b.
- Generacion de aplicaciones completas con pruebas funcionales verificables en sandbox.
- Capacidad de seguir instrucciones de seguridad y calidad durante la generacion de codigo.
- Soporte de tool calling y function calling heredado del modelo base (no confirmado explicitamente en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think para el razonamiento interno, segun el formato del modelo base.

## Casos de uso

- Generacion de APIs y servicios backend seguros: el modelo puede producir endpoints en Python con validacion de entrada y practicas defensivas, ya que fue entrenado con recompensas que penalizan CWEs.
- Revision y correccion de codigo vulnerable: dado un fragmento con un CWE conocido, el modelo puede reescribirlo aplicando las correcciones aprendidas durante el RL con pruebas de seguridad.
- Automatizacion de pruebas de seguridad en CI/CD: integrado en un pipeline, puede generar parches y tests que se ejecutan en un sandbox antes de fusionar, aprovechando su entrenamiento con recompensas funcionales.
- Asistente de desarrollo en entornos regulados: para equipos que necesitan codigo con trazabilidad de seguridad, el modelo ofrece una tasa de exito de seguridad medible (sec_pass@1 de 71,7 en BaxBench).
- Generacion de aplicaciones de ejemplo y prototipos: con 20,9 mil millones de parametros y licencia Apache 2.0, puede desplegarse en infraestructura propia para generar esqueletos de aplicaciones funcionales.
- Educacion en programacion segura: puede usarse como referencia para mostrar como se escribe codigo que pasa pruebas de seguridad, comparando sus salidas con las del modelo base.
- Evaluacion comparativa de tecnicas de RL: sirve como caso de estudio de GRPO con recompensas verificables para investigadores que estudian alineamiento de codigo.

## Benchmarks y rendimiento

Resultados sobre los 24 prompts de BaxBench en Python reservados para evaluacion (16.384 tokens de salida, reasoning effort medium):

| Metrica | gpt-oss-20b-baxbench-b2 | Modelo base |
|---|---|---|
| sec_pass@1 | 71,7 | 41,2 |
| pass@1 | 85,8 | 56,7 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda al menos 48-80 GB.
- En cuantizacion de 8 bits: en torno a 21 GB de pesos, viable en una GPU de 24 GB con margen limitado.
- En cuantizacion de 4 bits: en torno a 11-12 GB de pesos, cabe en GPUs consumer como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- GPUs recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090, RTX 3090 o L40S para cuantizaciones de 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para cuantizaciones GGUF; el formato publicado es safetensors BF16, por lo que requiere conversion para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-baxbench-b2 | 20,9 mil millones | no disponible | Codigo backend seguro (GRPO) | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base) | 20,9 mil millones | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| gpt-oss-20b-baxbench-stage1 | 20,9 mil millones | no disponible | Etapa 1 del ajuste (seguridad, calidad, repeticion) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a los modelos de la misma familia.

## Limitaciones y advertencias

- El ajuste esta especializado en codigo backend en Python y en el benchmark BaxBench; su rendimiento en otros lenguajes o dominios no esta documentado.
- El conjunto de entrenamiento es reducido (48 prompts de BaxBench mas 80 generados), lo que puede limitar la generalizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs y librerias poco comunes.
- Los sesgos conocidos del modelo base no se documentan en la model card; no se han realizado evaluaciones de sesgo especificas.
- La model card no especifica los idiomas soportados; el entrenamiento se centro en Python y en el benchmark en ingles, por lo que el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de la competicion White Circle Halo y del modelo base antes de un uso comercial.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- Los resultados de seguridad (sec_pass@1 de 71,7) implican que aproximadamente un 28 por ciento de las generaciones no superan las pruebas de seguridad; no debe desplegarse sin revision humana en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superq-halo/gpt-oss-20b-baxbench-b2
- Etapa 1 del ajuste: https://huggingface.co/superq-halo/gpt-oss-20b-baxbench-stage1
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
