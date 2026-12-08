# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, preparada por Xylolabs para su ejecucion en aceleradores Tensix de Tenstorrent (NPUs, no GPUs convencionales). El modelo original es un transformer hibrido de NVIDIA con 31.577.940.288 parametros totales (unos 31,6 mil millones) y arquitectura de mezcla de expertos con 3 mil millones de parametros activos por token, de ahi el sufijo A3B. Esta version concreta sustituye los pesos de los expertos enrutados por formato block-floating-point bfloat4_b y deja atencion, Mamba-2 y experto compartido en bfloat8_b, reduciendo el repositorio empaquetado a 19,533 GB frente a los 63,2 GB del repo completo.

La relevancia de esta ficha es doble: por un lado documenta el modelo Nemotron 3.5 Lightning en su variante de 30B-A3B, pensada para inferencia de bajo coste por token gracias a su activacion dispersa; por otro, ilustra una ruta de despliegue alternativa a CUDA, orientada al hardware Tensix de Tenstorrent mediante las pilas tt-metal, ttnn y tt-forge. La cuantizacion BFP4 conserva una divergencia media de KL de 0,0328 frente a BF16 medida sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), lo que da una idea cuantitativa de la perdida introducida.

El modelo soporta seis idiomas declarados (ingles, espanol, frances, aleman, italiano y japones), se distribuye bajo licencia OpenMDW-1.1 y esta pensado para generacion de texto. No es un modelo nuevo entrenado por Xylolabs, sino un artefacto de cuantizacion y empaquetado sobre el checkpoint de NVIDIA, con los tensores MTP opcionales excluidos y num_nextn_predict_layers fijado a cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (MoE), atencion y capas Mamba-2; implementacion NemotronHForCausalLM en Transformers |
| Parametros totales | 31.577.940.288 (31,6 B) |
| Parametros activos | 3 B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en expertos enrutados; bfloat8_b en atencion, Mamba-2 in/out y experto compartido; bf16/float32 en el resto |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (carpeta bfp4/, con quant4.json e index de safetensors); requiere Transformers 5.23.0 |

## Arquitectura y entrenamiento

El checkpoint base es un transformer hibrido que combina capas de atencion con capas Mamba-2 dentro de un esquema de mezcla de expertos. El nombre del tensor de ejemplo en la model card (backbone.layers.0.mixer.in_proj.weight) confirma la presencia de modulos mixer, coherente con la implementacion NemotronHForCausalLM que Transformers 5.23.0 incorpora de serie. La activacion dispersa de 3 B parametros por token sobre 31,6 B totales reduce el coste computacional por token, lo que explica el calificativo Lightning.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si documenta esta ficha es el proceso de cuantizacion: los expertos enrutados se almacenan en bfloat4_b, mientras que atencion, Mamba-2 y experto compartido se mantienen en bfloat8_b y el resto en bf16 o float32. El empaquetado se realiza con las herramientas pack_tensix.py y verify_grid.py del repositorio tensix-bfp-gptq v0.1.0 (Apache 2.0), que permiten verificar el round-trip de los valores empaquetados contra los originales. Los tensores MTP opcionales se excluyen y num_nextn_predict_layers queda a cero, de modo que no hay decodificacion especulativa multi-token en este artefacto.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas (en, es, fr, de, it, ja).
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (apply_chat_template).
- Activacion dispersa MoE: solo 3 B parametros por token, lo que abarata la inferencia frente a un denso de 31,6 B.
- Ejecucion en NPUs Tensix de Tenstorrent mediante ttnn, con soporte de los formatos bfloat4_b y bfloat8_b en DRAM.
- Compatibilidad con la pila de Transformers 5.23.0 para inferencia estandar en GPU o CPU.
- Capacidades de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es exclusivamente text-generation.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal de este artefacto es ejecutar Nemotron 3.5 Lightning 30B-A3B en NPUs Tensix usando ttnn, empaquetando cada matriz con el dtype bfloat4_b o bfloat8_b segun quant4.json y verificando el round-trip con verify_grid.py.
- Servicio de generacion de texto multilingue: con soporte declarado de seis idiomas, encaja en APIs de chat para atencion al cliente o asistentes internos en entornos donde ya se dispone de aceleradores Tenstorrent.
- Prototipado de bajo coste por token: al activar solo 3 B parametros por token, resulta adecuado para cargas de generacion masiva donde el coste computacional por peticion es el factor limitante.
- Evaluacion de cuantizacion BFP4: la metrica de KL de 0,0328 frente a BF16 permite usar este checkpoint como referencia para medir el impacto de bfloat4_b en pipelines propios antes de adoptarlo en produccion.
- Investigacion en arquitecturas hibridas: al combinar atencion y Mamba-2 con MoE, sirve para estudiar el comportamiento de modelos hibridos en tareas de texto largo, siempre que se valide la ventana de contexto efectiva.
- Integracion en pipelines de Transformers: con Transformers 5.23.0 y device_map="auto" se puede desplegar en infraestructura GPU convencional para pruebas funcionales antes de migrar a Tensix.
- Generacion de documentacion y resumenes: tareas de texto sin requisitos de baja latencia que se beneficien de un modelo de 31,6 B con cuantizacion agresiva en los expertos.

## Benchmarks y rendimiento

La model card solo publica la divergencia de cuantizacion frente a BF16, no resultados de tareas estandar (MMLU, HumanEval, GSM8K u otras).

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 (Xylolabs BFP4) | 0,0328 |
| Posiciones evaluadas | 8.188 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano |
| Tamano empaquetado | 19,533 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria de acelerador estimada: el empaquetado BFP4 ocupa 19,533 GB, por lo que se necesita al menos esa cantidad de memoria de dispositivo, mas espacio para cache KV y activaciones.
- Hardware objetivo: NPUs Tensix de Tenstorrent mediante tt-metal, ttnn y tt-forge; no es un artefacto pensado para CUDA.
- GPU consumer: no se documenta soporte nativo de los formatos bfloat4_b y bfloat8_b en GPUs convencionales; la carga en Transformers se hace con dtype="bfloat16", lo que implica de-cuantizacion a bf16 en memoria y eleva el requisito muy por encima de los 19,5 GB.
- Opciones de despliegue: Transformers 5.23.0 con NemotronHForCausalLM; ttnn para Tensix; scripts pack_tensix.py y verify_grid.py del repo tensix-bfp-gptq. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Nemotron 3.5 Lightning 30B-A3B Tensix BFP4 | 31,6 B | 3 B | no disponible | OpenMDW-1.1 | Tensix (Tenstorrent) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,6 B | 3 B | no disponible | OpenMDW-1.1 | GPU generica (BF16) |
| Alternativas de mismo tamano y tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas util es contra el checkpoint BF16 del que deriva: misma arquitectura y mismos parametros, pero 63,2 GB de repositorio frente a 19,533 GB empaquetados y una divergencia KL de 0,0328. No se dispone de datos de rendimiento en tareas para comparar con otros modelos de la categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 en los expertos enrutados introduce una divergencia medible (KL 0,0328) respecto a BF16; en tareas sensibles a la precision conviene validar contra el modelo base.
- El artefacto esta empaquetado para Tensix; cargarlo en Transformers con dtype bfloat16 deshace la ventaja de tamano y exige mucha mas memoria.
- Los tensores MTP estan excluidos y num_nextn_predict_layers es cero: no hay decodificacion especulativa multi-token en esta version.
- La longitud de contexto no se documenta en la informacion disponible; no debe asumirse ninguna ventana concreta sin verificarla en el modelo base.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- El soporte de tool calling y de agentes no esta confirmado en la documentacion disponible.
- Licencia OpenMDW-1.1: antes de uso comercial deben revisarse los terminos del archivo LICENSE y las modificaciones listadas en NOTICE.
- Las herramientas pack_tensix.py y verify_grid.py tienen licencia Apache 2.0, distinta de la del modelo.
- El modelo se actualizo por ultima vez el 2026-12-08 y tiene 149 descargas, por lo que la comunidad de usuarios es muy reducida y el soporte practico es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts/blob/main/LICENSE
