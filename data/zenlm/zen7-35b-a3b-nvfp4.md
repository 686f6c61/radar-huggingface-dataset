# zenlm/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 Base 35B-A3B NVFP4 es el paquete de cuantizacion NVFP4 (FP4 de NVIDIA) del modelo base `zenlm/zen7-35b-a3b`, desarrollado por Zen LM en colaboracion con Hanzo AI y Zoo Labs. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de tipo Qwen4 MoE, pensado para generacion de texto, conversacion y tareas de codigo agentico, con soporte declarado de MCP (Model Context Protocol).

El paquete cuantizado en NVFP4 reduce el espacio de pesos a 4 bits por parametro en formatos nativos de las GPUs Blackwell y Hopper, manteniendo el modelo base intacto (la model card indica que la evaluacion corresponde a la version Base NVFP4 y que los paquetes Base, Coder y Cyber comparten indice de tensores pero contienen pesos distintos). El modelo declara 40 capas, 8 expertos enrutados por token sobre 256 posibles y una longitud maxima de posiciones de 1.048.576.

La relevancia actual radica en su licencia Apache-2.0 y en su empaquetado certificado con SHA-256 y manifiesto de liberacion, orientado a despliegues en produccion sobre hardware NVIDIA de ultima generacion con cuantizacion de bajo bit. No obstante, la model card advierte explicitamente que la "certificacion en formato emparejado" (paired-format) permanece sin verificar, y que el limite de posiciones no garantiza calidad de recuperacion a esa longitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer Mixture of Experts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la nomenclatura del ID es "35B-A3B", pero la model card no la confirma como cifra verificada) |
| Longitud de contexto | 1.048.576 posiciones (maximo de posiciones en config.json) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), cuantizacion de 4 bits por parametro; se menciona empaquetado "8-bit" y "modelopt" en las etiquetas |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 46.877.917.132 bytes en el indice de tensores, mas 24.549.824 bytes de pesos de recurrencia en `extras/zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura se identifica como **Qwen4 MoE** segun el `config.json`. La configuracion especifica 40 capas, 8 expertos enrutados por token seleccionados de un total de 256, `ple_layer_ids = [2]` (una capa de embedding posicional, PLE, en la capa 2) y un limite de 1.048.576 posiciones. El modelo base y el paquete NVFP4 comparten el indice de tensores (124.267 nombres de tensores en 7 shards), pero el README aclara que Base, Coder y Cyber contienen pesos distintos. Existen ademas "pesos de recurrencia" (`zen7_loop_weights.safetensors`) que sugieren un mecanismo de capas recurrentes o de bucle adicional, aunque la model card no lo describe en detalle.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, proceso de cuantizacion concreto con `modelopt`) **no estan disponibles** en la informacion proporcionada. La evaluacion SEI v1.0 se realizo con la version 4-bit NVFP4 sin herramientas (`tools` desactivadas) y con reservas temporales de memoria (HMEM) y test-time training desactivados, sin banco PLE montado, lo que indica que el protocolo de evaluacion excluye las capacidades ampliadas del modelo para medir el rendimiento base puro.

## Capacidades

- Generacion de texto conversacional multilingue (en, zh, multilingual).
- Razonamiento matematico y cientifico (evaluado en dominios de Matematicas, Ciencias Numericas y Ciencias Fisicas).
- Diseno de ingenieria y sistemas de software (dominios evaluados en Engineering Design y Software Systems).
- Programacion con orientacion agentica (`agentic-coding` segun las etiquetas).
- Soporte declarado de MCP (Model Context Protocol) para integracion de herramientas.
- Contexto extendido de hasta 1.048.576 posiciones, con la advertencia explicita de que el limite no implica calidad de recuperacion efectiva.

## Casos de uso

- **Asistencia para diseno de ingenieria**: el modelo obtiene 17.50/20 en Engineering Design en la evaluacion SEI, por lo que resulta apto para generar propuestas de diseno tecnico, validacion de requisitos y documentacion asistida.
- **Copiloto de programacion agentica**: las etiquetas `agentic-coding` y `mcp` le habilitan sobre pipelines de development con llamadas a herramientas; su cuantizacion NVFP4 permite ejecutarlo en GPUs de servidor modernas con reduccion de memoria.
- **Razonamiento cientifico y numerico**: el modelo puntua 12.97/20 en Ciencias Numericas y 13.56/20 en Ciencias Fisicas, lo que lo hace adecuado para tareas asistidas de fisica y analisis numerico en las que el acierto no sea critico (requiere revision humana).
- **Analisis y redaccion en contexto largo**: con 1M de posiciones teoricas, puede procesar documentos extensos, aunque la model card advierte que el contexto largo no garantiza calidad de recuperacion; conviene validar por tarea.
- **Chat multilingue en ingles y chino**: soporta los dos idiomas explicitamente, ideal para organizaciones con usuarios en esos mercados o para traduccion bilingue en atencion al cliente.
- **Integracion en pipelines de评测 automatizada**: la publicacion de recibos de evaluacion con SHA-256 y manifiestos de liberacion permite reproducir auditorias de modelo, algo util en entornos regulados.

## Benchmarks y rendimiento

Evaluacion SEI v1.0 (2026-12-25), 179 items en 25 familias, primeros respuestas sin herramientas, sin HMEM ni test-time training y sin banco PLE:

| Dominio | Items | Puntos |
|---|---:|---:|
| Engineering Design | 40 | 17.50 / 20 |
| Mathematics | 35 | 11.56 / 20 |
| Numerical Science | 46 | 12.97 / 20 |
| Physical Science | 34 | 13.56 / 20 |
| Software Systems | 24 | 14.17 / 20 |
| **Total** | **179** | **69.75 / 100** |

Los resultados corresponden a la version Base NVFP4 evaluada, con protocolo `386e0822442d` y panel `cf8c5ea9093f`. La model card indica que este protocolo difiere del usado en evaluaciones MLX de Zen 1–6 y que los digest SHA-256 permiten verificar integridad.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. El indice de tensores ocupa 46.877.917.132 bytes (~43,7 GiB) para los pesos de 7 shards; con cuantizacion FP4 de 4 bits, el modelo no cabe en GPUs consumer estandar de 24 GB en su configuracion completa sin offloading. **No se infiere el tamano exacto a partir del recuento de parametros, ya que la model card advierte de que ese recuento no esta verificado**.
- **GPU recomendadas**: NVIDIA Blackwell y Hopper segun las etiquetas (`blackwell`, `hopper`), que son las arquitecturas con soporte nativo NVFP4.
- **Cabida en consumer GPU**: no disponible; no se han publicado recomendaciones especificas para RTX 4090 o similares.
- **Opciones de despliegue**: transformers (segun la libreria declarada), `stepup` en Hugging Face Endpoints como `endpoints_compatible`, y las herramientas de cuantizacion NVIDIA ModelOpt para empaquetado NVFP4. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles.
- **Verificacion de descarga**: la model card recomienda descargar con `hf download zenlm/zen7-35b-a3b-nvfp4 --local-dir ./zen7-35b-a3b-nvfp4` y validar `SHA256SUMS` (8 archivos, 46.902.466.956 bytes totales).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con modelos de categorias equivalentes (otros MoE de ~35B o paquetes NVFP4 de otros fabricantes). La model card solo referencia las variantes Base, Coder y Cyber del propio Zen 7, indicando que comparten indice de tensores pero contienen pesos distintos.

## Limitaciones y advertencias

- **Cuantizacion NVFP4**: requieren soporte de arquitectura Blackwell/Hopper; el paquete puede no ejecutarse en GPUs consumer antiguas o en entornos que no implementen NVFP4 nativo.
- **Certificacion en formato emparejado sin verificar**: la model card afirma literalmente "Paired-format certification remains unverified", es decir, no hay garantia de equivalencia formal con el modelo base original en todos los formatos.
- **Contexto largo no garantizado**: la propia tarjeta advierte que "el limite de posiciones por si solo no establece calidad de recuperacion sobre esa longitud"; el uso con ventanas de millones de tokens debe evaluarse por caso.
- **Riesgo de alucinacion**: no se han publicado estudios de seguridad o tasa de alucinacion en la informacion disponible; como modelo de base cuantizado, no hay garantias de calibracion.
- **Idiomas**: soporte declarado solo para ingles, chino y "multilingue" sin listar idiomas concretos; no hay evidencia publica de calidad en castellano u otros idiomas.
- **Sesgos**: no se documentan en la informacion proporcionada; no hay evaluacion de sesgos publicada.
- **Evaluacion parcial**: el benchmark SEI excluye herramientas, HMEM y test-time training; es posible que las capacidades reales en despliegue difieran del puntaje publicado.
- **Licencia Apache-2.0**: uso comercial permitido con atribucion conforme a la licencia; consultar `NOTICE` para detalles de atribuciones adicionales.
- **Integridad y trazabilidad**: la model card enfatiza la verificacion SHA-256 y los identificadores de release (`v20261219-v2g-enso-v2-hardortho-a085`); se recomienda fijar revisiones concretas en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4)
- [Modelo base zenlm/zen7-35b-a3b](https://huggingface.co/zenlm/zen7-35b-a3b)
- [Manifiesto NVFP4](./zen7_nvfp4_manifest.json)
- [Indice de tensores](./model.safetensors.index.json)
- [Pesos de recurrencia](./extras/zen7_loop_weights.safetensors)
- [Configuracion Qwen4 MoE](./config.json)
- [Recibos de evaluacion SEI v1.0](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/tree/d9cb98bec1dfe80a6d3c24f46734e4bbf18f7a2c/eval_receipts)
- [SHA256SUMS](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/SHA256SUMS)
- [Licencia Apache-2.0](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/LICENSE)
- [Attributions / NOTICE](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/NOTICE)
- [Zen LM](https://zenlm.io)
- [Hanzo AI, Inc.](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
