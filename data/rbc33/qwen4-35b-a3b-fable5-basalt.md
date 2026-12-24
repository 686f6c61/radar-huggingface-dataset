# rbc33/qwen4-35b-a3b-Fable5-basalt

## Resumen

`rbc33/qwen4-35b-a3b-Fable5-basalt` es un paquete nativo del motor de inferencia Basalt (`qwen4-35b-a3b-Fable5.basalt`) construido a partir del modelo base `Qwen/Qwen4-35B-A3B` en precision BF16, al que se le ha fusionado el adaptador LoRA `adapter_bf16.safetensors` procedente de `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF`. El resultado es una variante orientada a generacion de codigo, derivada del checkpoint destilado "Fable-5 Coding", empaquetada por el autor `rbc33` en el formato propietario de Basalt.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del Qwen4-35B-A3B base (35.000 millones de parametros totales y una fraccion de parametros activos con prefijo "A3B") y esta convertido con cuantizacion NVFP4 para GPUs NVIDIA Blackwell (arquitecturas `sm_120` y `sm_121`). El paquete ocupa 45,4 GB en el repositorio de Hugging Face y se sirve mediante el motor Basalt v0.11.0, con soporte de contexto configurable hasta 65.536 tokens y cuantizacion del KV cache a int8.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 35B con cuantizacion FP4 en GPUs Blackwell de consumo (por ejemplo, una RTX 5060 Ti de 16 GB de VRAM) utilizando streaming de la tabla n-gram/PLE desde SSD hacia la RAM del sistema. Es un artefacto muy reciente (creado y actualizado el 24 de diciembre de 2026), sin descargas ni likes registrados en el momento de redactar esta ficha, por lo que debe tratarse como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Qwen4; inferida del nombre del modelo, no detallada en la model card |
| Parametros totales | 35.000 millones (35B), segun el identificador del modelo |
| Parametros activos | No disponible (el sufijo "A3B" sugiere aproximadamente 3.000 millones activos, dato no confirmado en la model card) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de ejemplo (`--max-context 65536`); el contexto maximo nativo del base no se indica |
| Tipos de cuantizacion | NVFP4 (pesos); KV cache en int8 (`--kv int8`); el modelo base se construyo en BF16 antes de la conversion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt); repo de 45,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` en BF16, un transformer con bloques MoE. Sobre esa base se fusiono el adaptador LoRA `adapter_bf16.safetensors` del modelo `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF`: la model card especifica que se combinaron 250 pares de LoRA coincidentes, fusionados en FP32 con escala 1.0 y guardados de nuevo en BF16. Posteriormente el resultado se convirtio con el convertidor nativo Qwen4-MoE de Basalt (`tools/convert/convert.py`, sin `--sections-from`) para preservar de forma nativa los anchos definidos en `config.json`.

La conversion a NVFP4 aplica cuantizacion de 4 bits de punto flotante propio de NVIDIA Blackwell. Un dato relevante es que los expertos enrutados se convirtieron sin datos de calibracion personalizados (`--expert-stats`), lo que puede afectar a la precision numerica de los expertos frente a una conversion calibrada. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo: el adaptador fusionado procede de un modelo destilado para codigo ("Coding-Distilled"), por lo que la generacion de codigo es la especialidad declarada.
- Razonamiento de multiples pasos: capacidades inferidas de la familia Qwen4-35B-A3B, no verificadas en la model card.
- Modo de razonamiento extendido: no disponible como dato explicito; si la familia base usa etiquetas think, no se documenta en este paquete.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Capacidad de servir contexto largo: la configuracion de ejemplo admite hasta 65.536 tokens con KV cache cuantizado a int8.
- Ejecucion con memoria hibrida GPU/RAM: soporta `--ple-io direct` (streaming de la tabla n-gram/PLE desde SSD) o `--ple-io ram` (tabla fijada en memoria), lo que permite desplegar el modelo en GPUs de 16 GB de VRAM con RAM del sistema adicional.

## Casos de uso

- Asistente de codigo integrado en el IDE: el adaptador destilado para codigo permite completar y explicar fragmentos en lenguajes habituales; el contexto de 65.536 tokens admite incluir varios ficheros del proyecto en el prompt.
- Revision de codigo en pipelines de CI/CD: servir el modelo con Basalt en `--port 8080` y exponer un endpoint compatible con `/v1/models` (como en el ejemplo de `llama-swap`) permite invocar el modelo desde scripts de revision automatica de pull requests.
- Generacion de tests unitarios: el modelo puede producir pruebas a partir de funciones y firmas de API incluidas en el contexto, con el KV cache int8 reduciendo el consumo de memoria en ejecuciones largas.
- Migracion de codigo entre lenguajes o frameworks: con el contexto largo disponible, se pueden pasar ficheros completos y pedir traducciones manteniendo las firmas y tipos.
- Despliegue en estacion de trabajo con GPU Blackwell de consumo: una RTX 5060 Ti de 16 GB con 32 GB de RAM del sistema puede servir el modelo usando `--ple-io direct`, lo que lo hace viable para prototipado y desarrollo local sin acceso a servidores.
- Experimentacion con tecnicas de cuantizacion NVFP4: el paquete sirve como caso de estudio para evaluar el impacto de convertir expertos MoE a 4 bits sin calibracion personalizada frente a alternativas calibradas.
- Servicio multi-modelo con `llama-swap`: el ejemplo de configuracion incluido en la model card permite alternar entre este modelo y otros paquetes Basalt con gestion de TTL y puertos dinamicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, ni comparativas con el modelo base sin el LoRA o con la version sin cuantizar.

## Requisitos de hardware

- VRAM: el repositorio pesa 45,4 GB; con cuantizacion NVFP4 el caso de uso documentado ocupa 16 GB de VRAM mas 32 GB de RAM del sistema (la tabla n-gram/PLE se envia por streaming con `--ple-io direct` o se fija en RAM con `--ple-io ram`).
- GPU recomendadas: NVIDIA Blackwell con `sm_120` o `sm_121`, como la RTX 5060 Ti de 16 GB citada en la model card. No se documenta soporte para A100, H100, RTX 4090 u otras arquitecturas, que previsiblemente no ejecutan NVFP4.
- GPU de consumo: cabe en una RTX 5060 Ti de 16 GB de VRAM con RAM del sistema suficiente (32 GB en el ejemplo); para otras GPU de consumo no hay datos publicados.
- Despliegue: el unico motor documentado es Basalt v0.11.0 (commit `14a54d7236`), mediante `bin/basalt serve` y registro `llama-swap`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato `.basalt` es propietario.
- Latencia y throughput: no disponibles.
- Entorno: el ejemplo de `llama-swap` fija `LD_LIBRARY_PATH=/usr/local/cuda-13.1/lib64`, por lo que se requiere CUDA 13.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `rbc33/qwen4-35b-a3b-Fable5-basalt` | 35B totales (MoE) | Hasta 65.536 tokens configurados | Sin benchmarks publicados | Apache 2.0 | `.basalt` (NVFP4), Basalt v0.11.0 |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales (MoE) | No disponible | No disponible en esta ficha | Apache 2.0 | BF16 en safetensors |
| `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF` | 35B totales (MoE) | No disponible | Sin benchmarks publicados | No disponible (probablemente la del base) | GGUF cuantizado |

La diferencia clave frente a ambos es el formato y el motor: el paquete de `rbc33` esta optimizado para NVFP4 en Blackwell y solo funciona con Basalt, mientras que el base permite otros motores y el GGUF es portable entre herramientas GGUF. No se dispone de benchmarks para comparar calidad de codigo frente al modelo base sin el LoRA.

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluacion de sesgo; el modelo hereda los sesgos del base y del adaptador destilado, que no estan analizados.
- Alucinacion: no hay datos de evaluacion que permitan caracterizar la tasa de alucinacion; el adaptador fusionado y la cuantizacion sin calibracion pueden degradar la fiabilidad numerica y factual.
- Cuantizacion sin calibracion: los expertos enrutados se convirtieron a NVFP4 sin `--expert-stats` personalizados, lo que supone un riesgo de perdida de calidad frente a una conversion calibrada; no hay datos que cuantifiquen el efecto.
- Restriccion de hardware: el paquete solo funciona en GPUs NVIDIA Blackwell (`sm_120`/`sm_121`) con Basalt v0.11.0 y CUDA 13.1; no es portable a otras GPU ni a otros motores.
- Idioma: no se listan idiomas soportados, por lo que no se garantiza un rendimiento adecuado en castellano ni en un conjunto concreto de lenguajes.
- Licencia: Apache 2.0, permisiva para uso comercial, pero debe verificarse la licencia del adaptador de origen y del base para usos concretos.
- Madurez: el modelo tiene cero descargas y cero likes en el momento de la ficha; es un artefacto experimental sin validacion comunitaria.
- Etiquetas del paquete: los tags mencionan `lora-merge`, lo que implica que el adaptador esta integrado en los pesos y no puede desactivarse ni ajustarse por separado.
- Documentacion escasa: no se indican tipos de cuantizacion adicionales, capacidades de tool calling ni resultados de evaluacion; para produccion se recomienda probar primero frente al base BF16.

## Enlaces

- Hugging Face: https://huggingface.co/rbc33/qwen4-35b-a3b-Fable5-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo del adaptador LoRA: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Motor Basalt (referencia de la model card): https://github.com/jesdga95/basalt (repositorio citado como `jesdga95/basalt`, version v0.11.0, commit `14a54d7236`)
- Descarga directa del paquete: `hf download rbc33/qwen4-35b-a3b-Fable5-basalt qwen4-35b-a3b-Fable5.basalt --local-dir models`
