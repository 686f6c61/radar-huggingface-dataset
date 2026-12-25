# Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF

## Resumen

Kanana-2 30B-A3B Instruct 2601 es la evolucion abierta de la familia Kanana desarrollada por Kakao Corp, disenada especificamente para cargas de trabajo de IA agentica: tool calling, seguimiento de instrucciones complejas y razonamiento logico. La arquitectura combina Multi-head Latent Attention (MLA) con un Mixture of Experts de 128 expertos, lo que permite activar solo 3B de parametros de un total de 30B y mantener alto throughput con un coste computacional reducido.

El modelo nativo soporta 32.768 tokens de contexto y seis idiomas (coreano, ingles, japones, chino, tailandes y vietnamita), con un tokenizador nuevo que mejora mas del 30% la eficiencia en coreano. Esta ficha documenta la version cuantizada en GGUF publicada por Xylolabs el 21 de diciembre de 2026, que incluye pesos de 8 a 2 bits con cuantizacion imatrix y tablas de fidelidad frente al modelo BF16 original.

Su relevancia practica es alta: permite ejecutar un MoE de 30B en hardware de consumo con cuantizaciones Q4_K_M (18,60 GB) o IQ4_XS (16,42 GB), manteniendo una fidelidad Top-1 superior al 87% respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention) |
| Parametros totales | 30.670.815.104 (30B) |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, Q2_K (imatrix) |
| Idiomas soportados | Coreano, ingles, japones, chino, tailandes y vietnamita |
| Licencia | Kanana License (other) |
| Formato de pesos | GGUF |
| Capas | 48 (1 densa + 47 MoE) |
| Expertos | 128 totales, 6 seleccionados, 2 compartidos |
| Vocabulario | 128.256 tokens |
| Tamano del repo | 159,7 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

Kanana-2 30B-A3B emplea un transformer con Multi-head Latent Attention (MLA), mecanismo que comprime las claves y valores en un espacio latente para reducir el coste de memoria de la cache KV en contextos largos. El bloque MoE reparte cada token entre 6 expertos seleccionados de un total de 128, mas 2 expertos compartidos, lo que fija en unos 3B los parametros efectivamente activos por token frente a los 30B totales. Solo la primera de las 48 capas es densa.

Kakao publico blogs separados de pre-entrenamiento y post-entrenamiento, pero en la informacion disponible no se detalla el numero exacto de tokens ni la composicion del dataset de entrenamiento, ni si se aplico RLHF o DPO. La model card indica que durante el pre-entrenamiento y post-entrenamiento no se utilizaron datos de usuarios de Kakao. La familia incluye variantes de razonamiento con modo de pensamiento deliberado, que usan etiquetas think para el pensamiento explicito.

## Capacidades

- Generacion de texto conversacional multidialogo.
- Tool calling y function calling disenados para IA agentica.
- Razonamiento paso a paso y resolucion de problemas complejos (variantes de razonamiento con etiquetas think).
- Seguimiento de instrucciones complejas en pipelines multi-paso.
- Soporte multilingue en seis idiomas: coreano, ingles, japones, chino, tailandes y vietnamita.
- Tokenizacion eficiente (mejora superior al 30% en coreano).
- Contexto largo nativo de 32.768 tokens para documentos extensos.
- Compatible con endpoints (tag `endpoints_compatible`) para despliegue gestionado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 32.768 tokens de ventana, y su soporte para coreano, japones y chino lo hace apto para mercados asiaticos.
- Agentes de automatizacion de tareas: por su optimizacion en tool calling, puede encadenar llamadas a APIs y ejecutar workflows multi-paso con bajo coste al activar solo 3B de parametros.
- Generacion de codigo en entornos con memoria limitada: la cuantizacion IQ4_XS (16,42 GB) permite ejecutar el modelo en GPU de 24 GB y usarlo como asistente de programacion local mediante llama.cpp.
- Analisis de documentos extensos: los 32.768 tokens de contexto permiten procesar informes, contratos o bases de conocimiento de decenas de paginas sin truncado.
- Despliegue en produccion con alto throughput: el MoE de 3B activos reduce el coste por token y permite servir muchas peticiones concurrentes en una sola GPU.
- Asistentes multilingues para e-commerce en Asia: la cobertura de tailandes y vietnamita (raros entre los modelos abiertos) permite internacionalizar chatbots sin modelos dedicados por idioma.
- Razonamiento en entornos con restricciones de hardware: las versiones Q4_K_M (18,60 GB) y Q3_K_M (14,73 GB) permiten ejecutar el modelo en portatiles o GPUs consumer para prototipado.

## Benchmarks y rendimiento

La model card de Xylolabs no publica benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. En su lugar publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas con llama.cpp b13270 y `-ngl 99`:

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 34,31 GB | 0,00464 | 0,00679 | 0,00510 | 0,00551 | 97,40% | 7/7 |
| Q6_K | 25,23 GB | 0,01302 | 0,01438 | 0,01436 | 0,01392 | 95,55% | 7/7 |
| Q5_K_M | 21,80 GB | 0,03070 | 0,03198 | 0,03836 | 0,03368 | 93,18% | 7/7 |
| Q4_K_M | 18,60 GB | 0,08632 | 0,07605 | 0,10768 | 0,09002 | 88,91% | 7/7 |
| IQ4_NL | 17,37 GB | 0,10415 | 0,09182 | 0,13703 | 0,11100 | 87,83% | 7/7 |
| IQ4_XS | 16,42 GB | 0,10668 | 0,09037 | 0,13697 | 0,11134 | 87,59% | 7/7 |
| Q3_K_M | 14,73 GB | 0,26854 | 0,21832 | 0,32059 | 0,26915 | 80,09% | 6/7 |
| Q2_K | 11,29 GB | 0,98830 | 0,79626 | 1,03381 | 0,93946 | 62,28% | 5/7 |

Por debajo de 4,5 bpw (Q3_K_M e inferiores), las cuantizaciones estan orientadas a entornos con memoria muy limitada y muestran degradacion notable de fidelidad.

## Requisitos de hardware

- Q8_0: 34,31 GB, requiere GPU de 40 GB o superior (A100 40GB, H100).
- Q6_K: 25,23 GB, cabe en RTX 4090 24 GB solo con offload parcial; en A100 40GB o L40S 48GB cabe completo.
- Q5_K_M: 21,80 GB, cabe en RTX 4090 24 GB dejando margen para la cache KV.
- Q4_K_M: 18,60 GB, opcion recomendada para RTX 4090 y GPUs de 24 GB.
- IQ4_XS: 16,42 GB, la opcion mas equilibrada para GPUs de 16-24 GB.
- Q3_K_M y Q2_K: 14,73 GB y 11,29 GB respectivamente, para GPUs de 16 GB o incluso soluciones con 12 GB de VRAM.
- Las cuantizaciones de 4 bits o menos, sumadas a la ventana de 32.768 tokens, requieren prever espacio adicional de cache KV; MLA reduce este coste frente a atencion estandar, pero el valor concreto depende de la herramienta de despliegue.
- Opciones de despliegue: llama.cpp (comando de inicio rapido en la model card con `llama-cli -hf Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF:Q4_K_M`), Ollama, LM Studio y cualquier servidor compatible con GGUF. vLLM y TGI no aparecen en la informacion disponible para esta cuantizacion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos | Referencia |
|---|---|---|---|---|---|---|
| Kanana-2 30B-A3B 2601 (esta ficha) | 30B | 3B | 32.768 | Kanana License | GGUF (cuantizada) | Xylolabs / Kakao |
| Kanana-2 30B-A3B 2601 (original) | 30B | 3B | 32.768 | Kanana License | safetensors (según Hub) | kakaocorp/kanana-2-30b-a3b-instruct-2601 |
| Kanana 1 32,5B | 32,5B | no disponible | no disponible | Kanana License | no disponible | Kakao |

No se dispone de datos de benchmarks comparativos con modelos similares de otros fabricantes en la informacion proporcionada. La model card menciona una tabla de rivales en `BENCHMARKS.md`, pero su contenido no esta incluido en los datos disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo generativo de 30B, puede producir informacion factualmente incorrecta, especialmente en tareas de razonamiento complejo y en idiomas distintos del ingles y el coreano.
- Cobertura idiomatica limitada: los seis idiomas oficiales no incluyen castellano; el rendimiento fuera de esas lenguas puede ser inferior.
- Cuantizacion agresiva: Q3_K_M y Q2_K degradan la fidelidad seriamente (Top-1 del 80,09% y 62,28% respectivamente); para produccion se recomienda Q4_K_M o superior.
- Licencia Kanana License (other): no es una licencia OSI estandar; es obligatorio revisar los terminos antes de uso comercial o de redistribucion.
- Datos de entrenamiento no confirmados: no se detalla el corpus ni los metodos de post-entrenamiento (RLHF/DPO), lo que limita la evaluacion de sesgos conocidos.
- No es un modelo multimodal: solo genera texto; no soporta vision ni audio ni generacion de imagenes.
- La version GGUF es una cuantizacion del modelo original; ante cambios de formato, el comportamiento puede diferir del modelo BF16.
- Ventana de contexto fija: peticiones con contexto superior a 32.768 tokens deben truncarse o dividirse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Coleccion Kanana-2: https://huggingface.co/collections/kakaocorp/kanana-2
- Blog de pre-entrenamiento: https://tech.kakao.com/posts/807
- Blog de post-entrenamiento: https://tech.kakao.com/posts/808
- Blog teaser: https://tech.kakao.com/posts/804
- Tabla completa de fidelidad (BENCHMARKS.md): https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-GGUF/blob/main/accuracy-by-size.csv
