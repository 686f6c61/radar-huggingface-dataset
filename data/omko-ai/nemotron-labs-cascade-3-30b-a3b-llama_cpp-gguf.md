# omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF es un repositorio de builds cuantizados en formato GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo Mixture-of-Experts de 30B de parametros totales y 3B activos con arquitectura hibrida Mamba-2/MoE/atencion, orientado a codigo agentico y uso de herramientas. El autor de la cuantizacion es omko-ai, que publica tres builds propios (Q2_0 de 9,7 GB y 12,8 GB, y Q4_0 de 19,2 GB) y las compara frente a siete builds publicos de terceros (netprojects, bartowski, 0xref, Jpluethe).

La relevancia de esta publicacion reside en que hace viable ejecutar un modelo MoE de 30B con ventanas de contexto de hasta 262.144 tokens en GPUs de consumo: el build Q2_0 de 12,8 GB cabe en una GPU de 16 GB con ese contexto completo, el Q2_0 de 9,7 GB cabe en 12 GB con 131.072 tokens y el Q4_0 de 19,2 GB cabe en 24 GB con 262.144 tokens. Ademas, el autor publica metricas de fidelidad respecto al original BF16 (mismo token top y KLD medio) sobre 316.291 tokens, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de adoptar un build.

El modelo es solo de texto, no incluye vision ni MTP (prediccion del siguiente token en multiples pasos) en estos builds, y requiere llama.cpp build b13489 o superior. La licencia declarada es OOML (`license: other`, `license_name: ooml`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / MoE / atencion (Mixture-of-Experts) |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | 3 B (30B-A3B) |
| Longitud de contexto | Hasta 262.144 tokens (131.072 en el build Q2_0 de 9,7 GB) |
| Tipos de cuantizacion | GGUF Q2_0 (9,7 GB y 12,8 GB) y Q4_0 (19,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (`license: other`, `license_name: ooml`) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados), capas de atencion y un bloque Mixture-of-Experts, con 30 mil millones de parametros totales de los que solo 3 mil millones se activan por token. Esta configuracion persigue un coste de inferencia propio de un modelo de 3B activos manteniendo la capacidad de un modelo de 30B. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; todos esos datos figuran como no disponibles.

En lo relativo a la cuantizacion, los builds aplican la receta propia del autor, Omko Fit v1 (documentada en el Space `omko-ai/README`, con changelog). La evaluacion de fidelidad se realizo comparando cada build con el modelo original en BF16 sobre 316.291 tokens generados por el propio original ante 200 prompts de datasets publicos de chat, codigo, uso de herramientas, matematicas y multilingue; los prompts no se emplearon para construir los builds. Las metricas son "same top token" (frecuencia con la que el build elige el mismo token siguiente que el original) y KLD medio sobre los 1.024 tokens mas probables del original, ambas medidas con el mismo build de llama.cpp y los mismos ajustes para todos los builds comparados. Ademas, el autor indica que estos builds corren sin MTP y sin vision, por lo que la decodificacion especulativa nativa y el soporte multimodal del modelo base no estan disponibles en esta distribucion.

## Capacidades

- Generacion de texto en conversaciones de un solo turno y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo orientado a tareas agenticas, segun la descripcion del modelo base ("agentic coding and tool use").
- Uso de herramientas y function calling en el marco del modelo base.
- Mantenimiento de contexto muy largo: hasta 262.144 tokens en los builds Q2_0 de 12,8 GB y Q4_0, y 131.072 tokens en el Q2_0 de 9,7 GB.
- Capacidad multilingue del modelo base no especificada en la ficha; los prompts de evaluacion incluyen datos multilingues, pero no se publica lista de idiomas.
- Entrada exclusivamente de texto: no hay soporte de vision en estos builds.
- Sin MTP (multi-token prediction) en estos builds.

## Casos de uso

- Agentes de codigo en local sobre GPU de consumo: con el build Q2_0 de 12,8 GB en una GPU de 16 GB se puede ejecutar el modelo completo con 262.144 tokens de contexto, suficiente para cargar un repositorio mediano y sostener sesiones de edicion con uso de herramientas.
- Asistentes de terminal o IDE en equipos de trabajo sin acceso a la nube: el build Q2_0 de 9,7 GB cabe en 12 GB de VRAM con 131.072 tokens, lo que permite integrar llamadas a herramientas (ejecucion de comandos, lectura de ficheros) mediante `llama-server` con la API compatible de OpenAI (`endpoints_compatible`).
- Analisis de documentos largos o codigo extenso en un solo paso: los 262.144 tokens de contexto permiten pasar ficheros de especificaciones, logs o modulos completos sin troceado ni recuperacion, lo que reduce errores de correlacion entre fragmentos.
- Despliegue en servidor modesto con llama.cpp: el Q4_0 de 19,2 GB entra en una GPU de 24 GB y ofrece la mayor fidelidad al original (95,8 % de mismo token top, KLD 0,020), adecuado para entornos de produccion donde prima la calidad sobre el ahorro de memoria.
- Evaluacion comparativa de cuantizaciones: el repositorio publica tablas de mismo token top y KLD frente a siete builds alternativos, lo que permite elegir un build segun el presupuesto de memoria y la perdida de calidad tolerada, por ejemplo IQ4_NL de netprojects o Q4_0 de bartowski.
- Pipelines de generacion de codigo en CI/CD con tool calling: al ser un MoE de 3B activos, la latencia por token es inferior a la de un modelo denso de 30B del mismo build, lo que lo hace apto para tareas de generacion de parches o resumen de cambios donde el coste por token importa.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el soporte de contexto largo permiten construir chatbots con memoria de conversacion extensa usando llama.cpp como unico runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si publica metricas de fidelidad de cuantizacion frente al original BF16, medidas sobre 316.291 tokens:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko Q2_0 9.7GB | 9,70 | 87,7 % | 0,162 |
| netprojects LayerFit-Q2_0 | 9,72 | 82,7 % | 0,301 |
| Omko Q2_0 12.8GB | 12,80 | 89,4 % | 0,123 |
| netprojects LayerFit-Q2_0_M | 13,85 | 87,6 % | 0,160 |
| Omko Q4_0 | 19,20 | 95,8 % | 0,020 |
| netprojects LayerFit-IQ4_NL | 17,98 | 93,8 % | 0,042 |
| bartowski Q4_0 | 18,27 | 85,9 % | 0,194 |
| 0xref FiskQ-IQ4_NL | 18,53 | 94,2 % | 0,037 |
| Jpluethe cascade-3-Q4_0-experts-Q8_0 | 18,90 | 95,4 % | 0,024 |
| bartowski IQ3_XS | 19,05 | 92,8 % | 0,055 |

Menor KLD es mejor. El autor advierte que el KLD depende del texto de evaluacion y debe compararse dentro de la misma tabla, no con mediciones hechas sobre otro corpus.

## Requisitos de hardware

- VRAM estimada: 9,7 GB (Q2_0 9.7GB), 12,8 GB (Q2_0 12.8GB) y 19,2 GB (Q4_0), sin contar el margen para KV cache segun contexto.
- GPU recomendadas segun el autor: 12 GB para el Q2_0 de 9,7 GB con 131.072 tokens de contexto; 16 GB para el Q2_0 de 12,8 GB con 262.144 tokens; 24 GB para el Q4_0 con 262.144 tokens.
- Cabe en GPU de consumo: si, en tarjetas de 12, 16 y 24 GB con los builds indicados.
- Opciones de despliegue: llama.cpp build b13489 o superior, con `llama-server` (comando de ejemplo con `-ngl 99 -c 262144 --temp 1.0 --top-p 0.95 --top-k 0`). No se documentan otros runtimes.
- Tambien ejecutable sobre CPU o cualquier GPU soportada por llama.cpp, segun el autor.
- Latencia y throughput estimados: no disponibles.
- Notas: los builds no incluyen MTP ni vision; los releases binarios recomendados incluyen `ubuntu-vulkan-x64` (Linux con GPU Intel o AMD) y `win-vulkan-x64` (Windows).

## Comparativa con modelos similares

| Build / modelo | Tamano | Same top token | Mean KLD | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Omko Q4_0 (este repo) | 19,20 GB | 95,8 % | 0,020 | 262.144 | OOML | Hugging Face |
| netprojects LayerFit-IQ4_NL | 17,98 GB | 93,8 % | 0,042 | no disponible | no disponible | Hugging Face |
| bartowski Q4_0 | 18,27 GB | 85,9 % | 0,194 | no disponible | no disponible | Hugging Face |
| 0xref FiskQ-IQ4_NL | 18,53 GB | 94,2 % | 0,037 | no disponible | no disponible | Hugging Face |
| Jpluethe Q4_0-experts-Q8_0 | 18,90 GB | 95,4 % | 0,024 | no disponible | no disponible | Hugging Face |

Frente al base original en BF16 (`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`), los builds cuantizados reducen drasticamente el peso en memoria (de un modelo de 31,6 B parametros a entre 9,7 y 19,2 GB) a cambio de una deriva medible en las probabilidades del siguiente token. No se dispone de comparativas frente a modelos de otra familia o tamanos distintos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: sin capacidad de vision ni multimodalidad en estos builds.
- Sin MTP: no se puede aprovechar la prediccion multi-token del modelo base; la velocidad de generacion puede ser inferior a la del original en configuraciones con decodificacion especulativa.
- Riesgo de alucinacion y sesgos: no hay informacion sobre alineamiento, filtros o evaluaciones de seguridad en la ficha.
- Idiomas: no se publica la lista de idiomas soportados; la evaluacion incluyo datos multilingues pero sin detalle por lengua.
- Licencia: OOML (`license: other`), con enlace al fichero LICENSE del repositorio. Es responsabilidad del usuario verificar las condiciones de uso comercial antes de desplegarlo en produccion.
- Calidad de cuantizaciones: los builds Q2_0 pierden alrededor del 10 % de coincidencia con el token top del original (87,7 % y 89,4 %), y su KLD es entre 6 y 8 veces mayor que el del Q4_0; para tareas sensibles conviene el Q4_0.
- Requiere llama.cpp build b13489 o superior; versiones anteriores pueden no cargar correctamente la arquitectura hibrida Mamba-2/MoE.
- La comparativa de KLD solo es valida dentro del corpus de evaluacion del autor; no debe extrapolarse a otros textos.
- Los datos de entrenamiento, seguridad y evaluaciones de sesgo del modelo base no se detallan en la ficha, por lo que no pueden auditarse a partir de esta informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta y changelog Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OOML: https://huggingface.co/omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF/blob/main/LICENSE
