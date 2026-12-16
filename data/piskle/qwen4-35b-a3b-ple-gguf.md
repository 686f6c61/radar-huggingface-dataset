# piskle/Qwen4-35B-A3B-PLE-GGUF

## Resumen

PLE-GGUF es un repositorio de cuantizaciones en formato GGUF de la tabla de embeddings por capa (per-layer embedding, PLE) del modelo Qwen4-35B-A3B de Alibaba. El autor, piskle, publica todas las variantes de cuantización posibles de esa tabla, que ronda los 20.000 millones de parámetros y que, por su estructura, es especialmente sensible a la cuantización agresiva; de ahí que no circulen cuantizaciones I-quant o K-quant estándar para esta parte del modelo.

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del nombre. La tabla PLE permite retener calidad sin incrementar el coste de cómputo, y este repositorio facilita su uso en llama.cpp mediante el flag `--ple`, cargando la tabla como un fichero GGUF separado del resto de pesos.

La relevancia práctica es que permite ejecutar el modelo en equipos con 24 GB o 48 GB de VRAM/RAM eligiendo la cuantización adecuada de la tabla PLE, desde Q1_0 (2,88 GB) hasta BF16 (41 GB), sin necesidad de reentrenar ni modificar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con tabla de embeddings por capa (PLE) |
| Parametros totales | 35B en el modelo base; ~20.480.458.752 en la tabla PLE según metadatos del Hub |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0 (1.125 BPW), Q2_0 (2.25 BPW), MXFP4 (4.25 BPW), Q4_0 (4.5 BPW), Q4_1 (~5 BPW), Q5_0 (5.5 BPW), Q5_1 (~6.2 BPW), Q8_0 (8.5 BPW), BF16 (16 BPW) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tabla PLE separada del resto de pesos del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Una particularidad estructural es la tabla de embeddings por capa (PLE), de unos 20.000 millones de parámetros, que aporta capacidad de representación sin aumentar el cómputo por token, ya que se consulta de forma dispersa.

Este repositorio no contiene el modelo completo, sino únicamente las cuantizaciones GGUF de esa tabla PLE. La tabla es sensible a la cuantización: el autor indica que no se suben I-quant ni K-quant porque degradan la calidad de forma notable. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino (idiomas declarados en la model card).
- Razonamiento y código heredados del modelo base Qwen4-35B-A3B, aunque no se detallan capacidades específicas en la información disponible.
- Ejecución en llama.cpp mediante `llama-cli` o `llama-server` con el flag `--ple` para cargar la tabla PLE como fichero GGUF independiente.
- Selección de cuantización de la tabla PLE según presupuesto de VRAM/RAM, desde 2,88 GB (Q1_0) hasta 41 GB (BF16).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en equipos con 24 GB de VRAM/RAM: usar Q4_0 (11,5 GB) para la tabla PLE junto con el resto del modelo cuantizado permite ejecutar Qwen4-35B-A3B en una RTX 4090 o similar, manteniendo calidad indistinguible de MXFP4 según el autor.
- Despliegue en servidores con 48 GB de VRAM: Q5_1 (~6,2 BPW, 15,4 GB) es la opción recomendada por el autor para este rango, equilibrando velocidad y calidad.
- Flujos que requieren calidad casi sin pérdida: Q8_0 (8,5 BPW, 21,8 GB) es la opción recomendada para la mayoría de casos; BF16 (41 GB) queda reservado para workflows que exijan calidad sin pérdida.
- Inferencia local con llama-server: el repositorio está pensado para usarse con `llama-server` y `llama-cli` de llama.cpp, cargando la tabla PLE con `--ple` para servir el modelo vía API HTTP.
- Experimentación con cuantización de tablas de embeddings: útil para investigadores que quieran evaluar el impacto de distintas cuantizaciones (Q1_0 a BF16) sobre la calidad del modelo, ya que el repo incluye todas las variantes.
- Evaluación comparativa de formatos (MXFP4 frente a Q4_0/Q4_1): el autor señala que MXFP4 y Q4_0 son indistinguibles, lo que permite usar cualquiera de los dos según disponibilidad de soporte en la build de llama.cpp.
- Pruebas en entornos con recursos muy limitados: Q1_0 (2,88 GB) y Q2_0 (5,76 GB) permiten explorar el modelo en máquinas pequeñas, aunque el autor no los recomienda para uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM para la tabla PLE según cuantización: Q1_0 2,88 GB; Q2_0 5,76 GB; MXFP4 10,9 GB; Q4_0 11,5 GB; Q4_1 12,8 GB; Q5_0 14,1 GB; Q5_1 15,4 GB; Q8_0 21,8 GB; BF16 41,0 GB. A esto hay que sumar el resto de pesos del modelo base Qwen4-35B-A3B, no incluidos en este repo.
- El autor recomienda Q4_0 para sistemas con 24 GB o menos de VRAM/RAM, y Q5_1 para sistemas con 48 GB o menos.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el requisito práctico es disponer de VRAM/RAM suficiente para la suma de la tabla PLE más el resto del modelo.
- Despliegue: llama.cpp (compilado con `-DGGML_NATIVE=ON`), usando `llama-cli` o `llama-server` con el flag `--ple` apuntando al fichero GGUF de la tabla PLE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| piskle/Qwen4-35B-A3B-PLE-GGUF (este repo) | ~20,5B en tabla PLE (modelo base 35B MoE) | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | no disponible | apache-2.0 | Pesos originales en Hugging Face |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B | no disponible | apache-2.0 | GGUF en Hugging Face (no incluyen tabla PLE separada) |

La diferencia clave frente a otras cuantizaciones GGUF del modelo base es que este repositorio separa la tabla PLE en un fichero propio, permitiendo cuantizarla de forma independiente y con un rango más amplio de opciones (incluidas Q1_0/Q2_0 y BF16) que las cuantizaciones estándar del modelo completo.

## Limitaciones y advertencias

- Este repositorio contiene solo la tabla PLE cuantizada, no el modelo completo; es necesario descargar también el resto de pesos de Qwen4-35B-A3B en GGUF.
- La tabla PLE es sensible a la cuantización: el autor desaconseja explícitamente Q1_0 y Q2_0 para uso real ("not recommended").
- Solo se declaran los idiomas inglés y chino; el rendimiento en castellano no está documentado.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto en la información proporcionada.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen4-35B-A3B antes de desplegar en producción.
- Requiere una build de llama.cpp con soporte para el flag `--ple`; versiones antiguas no podrán cargar la tabla PLE.
- El autor advierte que MXFP4 y Q4_0 son indistinguibles en calidad, pero la elección depende del soporte de cada formato en la build de llama.cpp utilizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/piskle/Qwen4-35B-A3B-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
