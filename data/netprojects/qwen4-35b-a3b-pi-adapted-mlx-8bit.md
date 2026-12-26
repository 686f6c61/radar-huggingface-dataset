# netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit

## Resumen

Qwen4-35B-A3B-pi-adapted-MLX-8bit es una cuantizacion de 8 bits en formato MLX, realizada por NetProjects con su receta LayerFit, de Qwen4 35B A3B (un transformer MoE de la familia Qwen) con el adaptador pi de Harness Hub ya fusionado en los pesos. El adaptador entrena el modelo para actuar como backend del agente de programacion [pi](https://github.com/earendil-works/pi) en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). No requiere cargar un adaptador separado.

El lanzamiento es relevante porque lleva un MoE de 35B parametros totales (3B activos, segun la nomenclatura de la serie) a un unico paquete autocontenido de 62,0 GB para Apple Silicon, con pesos cuantizados por sensibilidad, un cabezal MTP incluido y soporte de texto, imagen y tool calling. La ventana de contexto y los idiomas soportados no aparecen en la informacion disponible.

La model card incluye mediciones de fidelidad frente al BF16 fusionado (93,2% de acuerdo top-1 en texto y codigo; 96,0% en respuestas de chat) y reportes de Harness Hub sobre la eficiencia del adaptador (9 a 11% menos tokens de salida en Terminal-Bench 2.1 y 19 a 33% menos en SWE-bench Pro en el modelo sin cuantizar), pero no se ha evaluado el build cuantizado en esos benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe; incluye linear attention, shared experts, hyper-connections y cabezal MTP) |
| Parametros totales | 35B (segun denominacion; recuento sin verificar, no se infiere del tamano de pesos) |
| Parametros activos | 3B (A3B, segun denominacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en MLX (receta LayerFit); repo alternativo en 2,5-bit, 3-bit, 4-bit, 5-bit y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (62,0 GB); build alternativo en GGUF para llama.cpp |
| Repositorio | 114,7 GB |
| Libreria | mlx (runtime Qwen4 de oMLX 0.8.5) |
| Modelo base | harness-hub/Qwen4-35B-A3B-pi-adapted (adaptador pi sobre Qwen/Qwen4-35B-A3B) |
| Fecha de creacion | 9 de diciembre de 2026 |
| Ultima actualizacion | 26 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4 35B A3B, un transformer de mezcla de expertos (MoE) que incluye caminos de atencion completa y atencion lineal, expertos compartidos, hyper-connections y un cabezal MTP (multi-token prediction), todos ellos presentes en este build. El adaptador pi de Harness Hub (revision `a611deb0`) se fusiono sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) mediante W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena. Dispone tambien de una tabla n-gram de 23,0 GB cuantizada a 8 bits y mapeable en memoria.

La cuantizacion sigue la receta LayerFit de NetProjects: asigna mas bits a las capas de mayor sensibilidad medida y menos a las demas; en esta build los caminos siempre activos (atencion, atencion lineal, expertos compartidos, hyper-connections) y los expertos enrutados quedan a 8 bits. No hay datos en la informacion disponible sobre composicion del dataset de preentrenamiento, numero de tokens ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Entrada de imagen junto con texto.
- Tool calling / function calling y uso de resultados de herramientas, validado en la model card con una llamada estructurada y la aplicacion del resultado.
- Razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) gracias al adaptador pi.
- Actuacion como agente de programacion (integrable con el agente pi).
- Multilingue: no disponible.
- Cabezal MTP (multi-token prediction) incluido, utilizable para decodificacion especulativa.

## Casos de uso

- Agente de programacion en local: usar el modelo como backend de pi en un Mac con Apple Silicon, con el adaptador ya fusionado y sin cargar un LoRA aparte; el formato MLX evita dependencias de CUDA.
- Tareas de edicion de repositorios y resolucion de issues: el adaptador pi reduce el numero de tokens de salida (19 a 33% en SWE-bench Pro, segun Harness Hub, sobre el modelo sin cuantizar) y de llamadas a herramientas por intento resuelto, lo que abarata iteraciones largas.
- Automatizacion con herramientas: el modelo emite llamadas estructuradas y consume sus resultados; se puede exponer mediante el servidor oMLX y conectar a scripts de CI o automatizaciones locales.
- Analisis de capturas y diagramas: el pipeline admite imagen y texto; por ejemplo, pasar errores de compilacion en imagen o diagramas de arquitectura junto con la pregunta.
- Asistente de codigo offline con restricciones de privacidad: el runner `run_qwen4.py` funciona con `HF_HUB_OFFLINE=1`, por lo que se puede desplegar en entornos sin salida a Internet.
- Experimentacion en investigacion sobre cuantizacion: los datos de fidelidad frente a BF16 (93,2% top-1 en texto y codigo; 96,0% en chat; KL medio 0,019 y 0,025) permiten reproducir comparativas con el repo de 6-bit, 4-bit o GGUF.
- Uso en Macs con menos memoria: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX descargan a SSD parte del modelo y de los expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. Harness Hub reportan, sobre el modelo sin cuantizar bajo pi, la misma precision que el base dentro del ruido en cada nivel de esfuerzo, pero no se midio este build.

Datos de fidelidad frente al BF16 fusionado (mismos token ids en ambos lados):

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 93,2% | 0,019 |
| Respuestas de chat (12 prompts) | 451 | 96,0% | 0,025 |

Reportes de Harness Hub para el adaptador pi (modelo sin cuantizar):

| Benchmark | Diferencia frente al base |
|---|---|
| Terminal-Bench 2.1 | 9 a 11% menos tokens de salida, misma precision dentro del ruido |
| SWE-bench Pro | 19 a 33% menos tokens de salida, misma precision dentro del ruido |

## Requisitos de hardware

- Disenado para Apple Silicon y el runtime Qwen4 de oMLX 0.8.5 (instalacion via Homebrew `jundot/omlx/omlx`). No hay builds CUDA en este repo.
- Los pesos ocupan 62,0 GB, mas la tabla n-gram de 23,0 GB (mapeable en memoria); el repositorio completo son 114,7 GB. El tamano de memoria unificada necesario para inferencia no esta indicado.
- En Macs con menos memoria, oMLX permite usar `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para descargar partes a SSD.
- Alternativas de cuantizacion del mismo modelo adaptado: 2,5-bit, 3-bit, 4-bit, 5-bit y 6-bit en MLX, y GGUF para llama.cpp.
- El ejemplo de ejecucion necesita el Python de oMLX con `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Adaptador incluido | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-MLX-8bit (este) | MLX 8-bit, 62,0 GB | 35B MoE (3B activos) | pi (fusionado) | Apache 2.0 | Para Apple Silicon con oMLX |
| Qwen4-35B-A3B-pi-adapted-MLX-6bit | MLX 6-bit | 35B MoE | pi | Apache 2.0 | Misma familia, menor huella |
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | MLX 4-bit (LayerFit) | 35B MoE | pi | Apache 2.0 | Opcion para Macs modestos |
| Qwen4-35B-A3B-pi-adapted-GGUF | GGUF | 35B MoE | pi | Apache 2.0 | llama.cpp, incluye fichero de imagen |
| Qwen4-35B-A3B-opencode-adapted / hermes-adapted | MLX LayerFit 4-bit y GGUF | 35B MoE | Otros adaptadores | Apache 2.0 | Mismo base con otros adaptadores de agente |
| Qwen/Qwen4-35B-A3B | BF16 | 35B MoE | Ninguno | Apache 2.0 | Solo texto e imagen; sin afinado para pi |

No hay datos disponibles sobre ventana de contexto de los modelos comparados. Se desconoce si existe una build MLX de 8 bits sin adaptador: la model card menciona una LayerFit MLX 8-bit del Qwen4 base (enlace "Qwen4 LayerFit MLX 8-bit"), lo que sugiere la existencia de otro repo de NetProjects con la misma configuracion de cuantizacion.

## Limitaciones y advertencias

- Alcance del recuento de parametros sin verificar; el tamano de pesos y el repositorio no se infieren de ese dato.
- Solo Apple Silicon: depende del runtime Qwen4 de oMLX 0.8.5; no hay soporte documentado para CUDA ni para otras librerias, salvo el repo GGUF para llama.cpp.
- No se ha evaluado el build cuantizado en Terminal-Bench 2.1 ni SWE-bench Pro: las mejoras de eficiencia son del adaptador sobre el modelo sin cuantizar.
- La fidelidad frente a BF16 se midio sobre 7.488 posiciones en texto/codigo y 451 en chat; el KL medio de 0,019 y 0,025 indica perdida no nula en las trayectorias de los expertos enrutados.
- Sesgo, riesgo de alucinacion, idiomas y contexto maximo: no disponibles en la informacion proporcionada. Como modelo generativo, el riesgo de alucinacion existe y debe mitigarse con herramientas y verificacion externa.
- Licencia Apache 2.0, igual que Qwen4 y el adaptador, por lo que permite uso comercial con las obligaciones de atribucion y avisos de la licencia.
- No esta afiliado a Alibaba Group, el equipo Qwen, Harness Hub ni Earendil; la marca LayerFit es de NetProjects.
- Las cifras de ahorro de tokens proceden de Harness Hub y podrian cambiar con actualizaciones del adaptador (ya se produjo una actualizacion a la version "all-effort" el 23 de diciembre de 2026).
- Requiere fijar versiones concretas de dependencias (transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2) para que el runner funcione.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base sin adaptador: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit del Qwen4 base sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Builds alternativos del mismo modelo: 2,5-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit), 3-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit), 4-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit), 5-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit), 6-bit (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit), GGUF (https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF)
- Builds con otros adaptadores de Harness Hub: OpenCode (https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit y https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF) y Hermes (https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit y https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF)
- NetProjects: https://netprojects.com
