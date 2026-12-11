# open-athena/Grug-67B-A2B-Datakit-SFT-Repro-262K-Step1024-2026.10.28

## Resumen

Grug-67B-A2B-Datakit-SFT-Repro-262K-Step1024-2026.10.28 es un checkpoint intermedio de ajuste supervisado (SFT) publicado por open-athena sobre su modelo base Snowball-67B-A2B. Se trata de un modelo de mezcla de expertos (MoE) con 67.078.882.816 parametros totales y una ventana de contexto que, a juzgar por el sufijo "262K" del nombre, alcanza los 262.144 tokens. El sufijo "A2B" indica aproximadamente 2.000 millones de parametros activos por token, lo que lo situa en la categoria de MoE de activacion dispersa.

El checkpoint corresponde al paso 1.024 de un proceso de SFT sobre el dataset interno "Datakit", y su nombre incluye la fecha 2026.10.28. Es, por tanto, una instantanea intermedia de entrenamiento mas que un modelo final pulido, lo que condiciona su uso: resulta adecuado para investigacion, evaluacion de trayectorias de entrenamiento y reproduccion de experimentos, pero no esta pensado como modelo de produccion.

La relevancia de esta ficha es limitada por la escasez de informacion publica: la model card no detalla composicion del dataset, numero de tokens de entrenamiento ni resultados de benchmarks, y el acceso esta restringido (gated) en Hugging Face. Aun asi, sus caracteristicas estructurales (MoE de 67B con 2B activos y contexto de 262K) lo convierten en un objeto de estudio interesante dentro del ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia "grug_moe" |
| Parametros totales | 67.078.882.816 (67,08 B) |
| Parametros activos | Aproximadamente 2 B por token (sufijo "A2B") |
| Longitud de contexto | 262.144 tokens (segun el sufijo "262K") |
| Tipos de cuantizacion | no disponible (solo se confirman pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) identificada en los tags como "grug_moe", derivada del modelo base Snowball-67B-A2B. El nombre del base incluye sufijos tecnicos ("qk175-skew8") que apuntan a decisiones de diseno en las proyecciones query/key y en el reparto de carga entre expertos, aunque la model card no desarrolla estos detalles. Con 67B parametros totales y unos 2B activos, el modelo sigue el patron de activacion dispersa tipico de MoE: alto coste de memoria pero coste computacional por token comparable a un modelo denso de 2B.

El checkpoint es el resultado de un ajuste supervisado (SFT) sobre el dataset "Datakit" de open-athena, detenido en el paso 1.024. No se dispone de informacion sobre el numero de tokens de SFT, la composicion del dataset, ni si hubo fases posteriores de RLHF o DPO. El sufijo "Repro" sugiere que el checkpoint forma parte de un esfuerzo de reproducibilidad de experimentos. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" y la pipeline "text-generation".
- Razonamiento y generacion de codigo: capacidades esperables en un modelo SFT de esta familia, aunque no verificadas con benchmarks publicos.
- Ventana de contexto larga de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento SFT: al ser un checkpoint intermedio del paso 1.024, permite estudiar como evoluciona la calidad de las respuestas a lo largo del ajuste y comparar con checkpoints posteriores del mismo run.
- Reproduccion de experimentos: el sufijo "Repro" y la publicacion del checkpoint facilitan replicar resultados de SFT sobre el base Snowball-67B-A2B en entornos de investigacion.
- Procesamiento de documentos largos: con 262K tokens de contexto, puede emplearse en tareas de resumen o extraccion sobre corpus extensos (informes, expedientes, bases de codigo), siempre que se acepte el acceso restringido.
- Evaluacion comparativa de arquitecturas MoE: sirve como punto de referencia para medir el equilibrio entre 67B parametros totales y 2B activos frente a modelos densos de tamano similar en tareas de generacion.
- Prototipado de asistentes conversacionales: la pipeline text-generation y el tag conversational permiten integrarlo en demos de chatbot multi-turno con contexto largo.
- Analisis de sesgos y alineacion en checkpoints intermedios: util para estudiar que comportamientos aparecen y desaparecen durante el SFT antes de llegar a un modelo final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 134 GB solo para pesos (67,08 B parametros x 2 bytes), mas overhead de activaciones y cache KV, lo que exige multiples GPU.
- VRAM estimada en cuantizacion de 8 bits: en torno a 67 GB; en 4 bits, en torno a 34-40 GB, aunque no se confirman cuantizaciones oficiales en el repo.
- GPU recomendadas: para BF16, configuraciones multi-GPU con A100 80 GB, H100 80 GB o H200; para cuantizaciones bajas, posible en 2 x RTX 4090 (24 GB) o una RTX 6000 Ada (48 GB) con 4 bits, segun el soporte de cuantizacion que se implemente.
- Cabe en GPU de consumo: solo con cuantizacion agresiva y reparto entre varias tarjetas; no en una unica GPU de 24 GB en precision completa.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura MoE concreta.
- Latencia y throughput estimados: no disponibles; con 2B parametros activos el coste por token deberia ser bajo en comparacion con un denso de 67B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para este checkpoint, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Grug-67B-A2B-Datakit-SFT-Repro-262K-Step1024 | 67,08 B | ~2 B | 262.144 | openmdw-1.1 | Restringido (gated) |
| Snowball-67B-A2B-base-262k-qk175-skew8 (modelo base) | 67 B (aproximado) | ~2 B | 262.144 | no disponible | no disponible |
| Alternativas MoE de ~60-70B con ~2-3B activos (p. ej. familias tipo Mixtral o Qwen MoE) | 46-70 B | 2-13 B | 32K-128K | variables | publicas |

La comparativa con alternativas comerciales o comunitarias queda como "no disponible" en terminos de rendimiento, ya que no hay benchmarks de este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 1.024): no es un modelo final; la calidad puede ser inferior a la de un modelo completamente entrenado y pulido.
- Ausencia total de benchmarks publicados: no es posible evaluar su rendimiento real frente a alternativas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso y su reproducibilidad abierta.
- Idiomas no declarados: se desconoce el soporte multilingue y el comportamiento en castellano.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de evaluacion no puede cuantificarse.
- Sesgos conocidos: no documentados en la model card.
- Licencia openmdw-1.1: conviene revisar sus terminos antes de cualquier uso comercial, ya que impone condiciones especificas que no se detallan aqui.
- Repositorio de 134,2 GB: el despliegue exige infraestructura de almacenamiento y memoria considerable.
- Sin confirmacion de soporte en motores de inferencia populares (vLLM, llama.cpp, TGI): la integracion puede requerir trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-Repro-262K-Step1024-2026.10.28
- Modelo base: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew8
- Perfil del autor: https://huggingface.co/open-athena
