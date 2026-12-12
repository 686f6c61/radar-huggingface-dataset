# OpensourceWTF/Qwen4-35B-A3B-HINT4

## Resumen
Qwen4-35B-A3B-HINT4 es un pack cuantizado del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Lo publica el usuario independiente OpensourceWTF y emplea los formatos propietarios HINT4L (4 bits para los expertos enrutados) y HINT8 (8 bits con rotación de Hadamard para el tronco), generados con la librería TurboNAX. El objetivo es reducir el peso del modelo manteniendo una fidelidad alta respecto al modelo BF16 original.

El modelo base declara 35B de parámetros, pero el recuento real de safetensors del pack asciende a 40.581.572.243 parámetros. El pack ocupa 63,41 GB en disco, de los cuales 40,96 GB corresponden a una tabla n-gram en BF16 alojada en el embedding de la capa 1, que no se cuantiza. Sin esa tabla, el pack pesa 22,45 GB.

La relevancia actual radica en su orientación a Apple Silicon: se sirve mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`, que ejecuta las operaciones int8 sobre los aceleradores neuronales (NAX) de los chips Apple M5. Es una opción de despliegue local en hardware de Apple, no en GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) |
| Parametros totales | 40.581.572.243 (recuento real de safetensors); 35B nominales en el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4,375 bits/peso en expertos enrutados), HINT8 (8,125 bits/peso en tronco), 4,623 bits/peso global en pesos lineales cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos de la familia Qwen4. En este pack, los expertos enrutados se cuantizan con HINT4L: cada bloque de 256 pesos se rota con una matriz de Hadamard con signo de 256 puntos, se almacena un código de 4 bits por peso, un selector de 4 bits por cada grupo de 16 pesos que elige una fila de una tabla int8 fija de 16 filas, y una escala f32 por bloque. El tronco (capas lineales fuera de los expertos enrutados) usa HINT8: misma rotación, código int8 por peso y escala f32 por bloque de 256 pesos.

Los códigos los eligió GPTQ a partir de los hessianos del modelo BF16 sobre texto de RedPajama. Los kernels de TurboNAX incorporan las tablas de consulta, por lo que el pack no las almacena. El pack incluye además una cabeza MTP (multi-token prediction) con 2 bancos de expertos y 16 matrices del tronco. La tabla n-gram de 20,48 mil millones de valores BF16 (40,96 GB) reside en el embedding de la capa 1 y no se ha cuantizado. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque la información disponible no detalla capacidades específicas.
- Código y matemáticas: no confirmadas explícitamente en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: cabeza MTP (multi-token prediction) presente en el pack.
- Inferencia optimizada para Apple Silicon mediante mlx-serve y el plugin `qwen4_hint8`.

## Casos de uso
- Despliegue local en Apple Silicon: el pack está diseñado para ejecutarse con mlx-serve sobre chips Apple M5, aprovechando los aceleradores neuronales para las operaciones int8. Adecuado para entornos de desarrollo en macOS sin GPU dedicada.
- Investigación en cuantización: sirve para estudiar el comportamiento de los formatos HINT4L y HINT8 frente al modelo BF16, con métricas de KLD y coincidencia top-1 publicadas.
- Evaluación de fidelidad de cuantización: la model card ofrece un protocolo reproducible (Wikitext-2, ventanas de 8.192 tokens) útil para comparar packs alternativos.
- Prototipado de asistentes conversacionales en local: al ejecutarse en un servidor MLX, permite probar flujos multi-turno sin depender de la nube, aunque el contexto máximo no está documentado.
- Pruebas de pipelines de inferencia MoE: el modelo permite validar el enrutado de 256 expertos por capa en hardware Apple.
- Benchmarking de kernels int8: útil para medir el rendimiento de TurboNAX y del plugin CommunityServe frente a otras implementaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio (vs BF16) | 0,039183 ± 0,000824 |
| Misma top-1 token | 92,21 ± 0,12 % |
| Ratio de perplejidad | 1,000051 ± 0,000710 |
| KLD p99 | 0,4358 |
| KLD maximo | 8,693 |

Medición realizada sobre Wikitext-2 (36 ventanas de 8.192 tokens, 294.876 posiciones puntuadas) en un M5 Ultra con 512 GB el 2026-12-11. La velocidad no se midió en este pack; la model card remite a una build anterior del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el pack ocupa 63,41 GB en disco; requiere al menos esa cantidad de memoria unificada para cargarse completo, incluyendo la tabla n-gram de 40,96 GB. Sin la tabla, el peso es de 22,45 GB.
- GPU recomendadas: chips Apple M5 (M5 Ultra con 512 GB es el hardware de referencia). No se documenta soporte para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no se indica compatibilidad con GPU de consumo convencionales; el formato depende de los kernels TurboNAX y de los aceleradores NAX de Apple M5.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (commit 0ffd0893) y TurboNAX (commit 13e349fc).
- Latencia y throughput: no medidos en este pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B nominales | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Qwen4-35B-A3B-HINT4 (este pack) | 40,58B reales | no disponible | Apache 2.0 | safetensors HINT4L/HINT8 | Hugging Face |
| Otros packs del mismo modelo | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de información sobre otros packs cuantizados del mismo modelo ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias
- Dependencia de hardware Apple M5: el pack solo se sirve con mlx-serve y los kernels TurboNAX, por lo que no es portable a GPU NVIDIA o AMD sin trabajo adicional.
- Tamaño efectivo elevado: la tabla n-gram BF16 de 40,96 GB representa dos tercios del pack y no se cuantiza, lo que limita el ahorro real de memoria.
- Fidelidad no perfecta: la coincidencia top-1 es del 92,21 %, con KLD máximo de 8,693 en algunas posiciones, lo que implica divergencias puntuales respecto al BF16.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni longitud de contexto máxima.
- Sesgos y alucinación: no se documentan sesgos conocidos; el riesgo de alucinación del modelo base no se evalúa en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base en su repositorio original.
- Métricas de velocidad ausentes: no se ha medido el rendimiento de este pack, lo que dificulta estimar latencia en producción.
- Fecha de publicación futura (2026-12): los datos deben tratarse con cautela hasta validación independiente.

## Enlaces
- Hugging Face del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- mlx-serve: https://github.com/ddalcu/mlx-serve
