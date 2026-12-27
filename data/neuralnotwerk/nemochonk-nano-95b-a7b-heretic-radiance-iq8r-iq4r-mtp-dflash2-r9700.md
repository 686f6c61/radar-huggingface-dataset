# NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700 es un conjunto de builds cuantizados y calibrados en formato Radiance (`.rad`) del modelo NemoChonk-Nano-95B-A7B-Heretic, la variante abliterada ("uncensored") de Mistral NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario NeuralNotwerk, partiendo de los pesos de synthetic0x y del drafter DFlash2 de tlwu, y está orientado específicamente a GPUs AMD Radeon AI PRO R9700 (arquitectura RDNA4, 32 GB de VRAM por tarjeta).

El modelo es un Mixture-of-Experts (MoE) de unos 95.000 millones de parámetros totales con unos 7.000 millones activos por token, derivado de la familia Mistral NemoChonk. El repo distribuye tres archivos: IQ8R (8 bits en las capas cuantizadas), IQ4R (4 bits, con expertos remuestreados) y IQ3R (3 bits, el único que cabe completo en dos R9700 con contexto de 1.048.576 tokens). Cada archivo incluye el modelo y dos drafters especulativos: la cabeza MTP propia de Mistral y DFlash2.

La relevancia actual es doble: por un lado, es una de las pocas builds cuantizadas con calibración GPTQ hecha para ROCm/RDNA4 y despliegue en dos tarjetas de consumo profesional de 32 GB; por otro, sostiene contexto de 1 millón de tokens a velocidades de 118-250 tok/s de salida con decodificación especulativa. Requiere un plugin adicional propio del autor porque el motor Radiance 2.12.0 stock no reconoce el archivo con doble drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; capas dense + expertos enrutados + expertos compartidos |
| Parametros totales | ~95B (95.000 millones) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | 1.048.576 tokens (1M) en el modelo base; límites prácticos según build y VRAM |
| Tipos de cuantizacion | IQ8R (8-bit en capas calibradas, expertos en MXFP4 original), IQ4R-V4 (4-bit trellis, GPTQ), IQ3R-V4 (3-bit trellis, GPTQ); activaciones int8; embeddings y vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license_name en README; license: other) |
| Formato de pesos | Radiance `.rad` (librería `radiance`), no safetensors ni GGUF |

Tamaños de los archivos del repo:

| Archivo | Tamaño | Bits efectivos |
|---|---:|---|
| `nemochonk-nano-heretic-iq8r-mtp-df2.rad` | 59,9 GB (55,8 GiB) | 8-bit en capas cuantizadas |
| `nemochonk-nano-heretic-iq4r-mtp-df2.rad` | 59,4 GB (55,3 GiB) | 4-bit |
| `nemochonk-nano-heretic-iq3r-mtp-df2.rad` | 47,7 GB (44,4 GiB) | 3-bit |

Nota del autor: los archivos 8-bit y 4-bit ocupan casi lo mismo porque los expertos (49,6 GB de los 63,3 GB del origen) ya venían en 4-bit MXFP4 desde Mistral, y ambos builds los mantienen a 4-bit; solo el 3-bit reduce los expertos a 3-bit trellis.

## Arquitectura y entrenamiento

NemoChonk-Nano-95B-A7B es un transformer MoE con unos 95B de parámetros totales y ~7B activos por token. La ruta de cuantización de NeuralNotwerk aplica GPTQ con calibración en todas las capas cuantizadas (no hay redondeo directo): expertos enrutados, expertos compartidos, proyecciones latentes, capas de atención, `lm_head`, capas no expertas de la cabeza MTP y el drafter DFlash2. La peculiaridad del build IQ8R es que mantiene los expertos en los pesos 4-bit MXFP4 originales de Mistral y solo aplica int8 en el resto, por lo que "8-bit" describe las capas efectivamente cuantizadas a 8 bits, no el archivo completo. Los embeddings y la torre de visión permanecen en BF16.

El modelo parte de una versión "abliterada" (reducción de rechazos) realizada por synthetic0x, que prohíbe el filtrado residual y no aplica alineamiento de seguridad reforzado. Sobre esa base, NeuralNotwerk añadió cuantización calibrada y doble soporte especulativo: la cabeza MTP (Multi-Token Prediction) nativa de Mistral y el drafter DFlash2 de tlwu, ambos embebidos en el mismo `.rad` y seleccionables por línea de configuración. Los detalles concretos de tokens de entrenamiento, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con torre de visión en BF16, capaz de combinar imagen y texto en la entrada.
- Razonamiento y modo "thinking" activable: las pruebas de velocidad reportadas por el autor usan el modelo con thinking activado.
- Generación de código y documentación técnica: el autor demuestra escritura de informes técnicos sobre código fuente y documentación.
- Contexto largo real de hasta 1.048.576 tokens (build 3-bit), con recuperación de información ("needle") verificada a 100k, 500k y 989k tokens (5 marcas encontradas de 5).
- Decodificación especulativa mediante doble drafter (MTP y DFlash2), seleccionable por configuración.
- MoE con ~7B parámetros activos, lo que permite mayor throughput que un denso de 95B.
- Sin filtrado de rechazos (abliterado); orientado a uso técnico y de investigación sin restricciones de negativa automática.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Escritura de informes técnicos sobre documentación y código fuente: el autor documenta exactamente este caso con Radiance y el modelo activado en modo thinking, generando un informe a partir de un prompt con la documentación y el código.
- Análisis de repositorios completos a contexto de 1M: gracias a los 1.048.576 tokens de ventana en el build IQ3R, es posible cargar un codebase grande o una documentación entera y hacer preguntas cruzadas.
- Búsqueda y localización de información en documentos masivos: la prueba de "needle in a haystack" con cinco códigos en 989k tokens verifica habilidades de recuperación de información puntual (no de razonamiento general sobre ese contexto).
- Servicio de inferencia multiusuario: el autor reporta throughput con 10k de entrada y 2.048 de salida; el build 8-bit es el de mayor precisión y el 4-bit un equilibrio.
- Despliegue en infraestructura AMD ROCm/RDNA4: caso de uso directo para quien disponga de dos Radeon AI PRO R9700 (PCIe 5.0 x16, tensor parallel 2) y quiera correr un MoE de 95B en local con cuantización calibrada.
- Generación de código y asistencia técnica interactiva: la velocidad de 150-250 tok/s de salida con decodificación especulativa lo hace válido para respuestas interactivas en tareas de ingeniería.
- Investigación sobre abliteración y seguridad: es un punto de referencia útil para estudiar el efecto de eliminar la alineación de seguridad sobre el rendimiento del MoE.
- Aplicaciones multimodales imagen-texto: el pipeline `image-text-to-text` permite describir, analizar y responder preguntas sobre imágenes, aunque la información disponible sobre su capacidad multimodal concreta es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Los datos de rendimiento publicados por el autor (dos R9700 a 210 W cada una, tensor parallel 2, PCIe 5.0 x16, KV cache `fp8`, sin caché de prompt, una petición, 1.024 tokens de salida):

| Prompt tokens | 8-bit MTP | 4-bit MTP | 3-bit MTP | 8-bit DFlash2 | 4-bit DFlash2 | Prompt tok/s (8b/4b/3b) |
|---:|---:|---:|---:|---:|---:|---:|
| 5k | 215 | 230 | 250 | 188 | 175 | 10.900 / 10.700 / 10.500 |
| 10k | 232 | 201 | 227 | 158 | 159 | 11.500 / 10.900 / 10.100 |
| 25k | 228 | 199 | 174 | 151 | 158 | 11.300 / 10.800 / 10.900 |
| 50k | 195 | 197 | 194 | 160 | 148 | 11.100 / 10.700 / 10.700 |
| 100k | 191 | 186 | 201 | 153 | 140 | 10.800 / 10.400 / 10.400 |
| 250k | 187 | 181 | 183 | 145 | 165 | 9.400 / 9.100 / 9.100 |
| 500k | 169 | 154 | 155 | 145 | 124 | 7.200 / 7.000 / 7.000 |

A 500k de prompt, el primer token tarda 70 s con el archivo 8-bit y 72 s con los otros dos.

A 1M de tokens (3-bit con MTP): un prompt de 991.000 tokens se leyó en 200 s (4.900 tok/s) y la generación corrió a 118 tok/s. En el test de "needle" (cinco códigos ocultos en 989.000 tokens, al 5, 25, 50, 75 y 95% del texto), encontró los cinco a 100k, 500k y 989k tokens.

Capacidad de contexto según el config del repo con dos tarjetas de 32 GB:

| | 8-bit | 4-bit | 3-bit |
|---|---:|---:|---:|
| Espacio de contexto (tokens) | 445.000 | 600.000 | 1.508.000 |

Notas del autor: el "drift" del 3-bit respecto al original es ~2x el de los otros dos builds; las velocidades se midieron con las tarjetas limitadas a 210 W (el valor de fábrica es 300 W) y el autor estima entre un 10% y un 25% más sin el límite, aunque no lo midió.

## Requisitos de hardware

- VRAM: el repo completo pesa 167 GB; cada archivo de modelo ocupa 59,9 GB (8-bit), 59,4 GB (4-bit) y 47,7 GB (3-bit). Con dos tarjetas de 32 GB, los builds caben pero el espacio real de contexto depende de cada cuantización: 445k (8-bit), 600k (4-bit) y 1.508k (3-bit) según los configs del repo.
- GPU objetivo declaradas: AMD Radeon AI PRO R9700 (32 GB, RDNA4), dos unidades en tensor parallel 2, PCIe 5.0 x16.
- Es compatible con ROCm; no se documentan requisitos para NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? El 3-bit (47,7 GB) no cabe en una sola GPU de 24 GB; requiere dos tarjetas de al menos 24-32 GB o una combinación de GPU + RAM. No hay datos sobre configuraciones alternativas.
- Opciones de despliegue: Radiance 2.12.0 stock (engine), con el plugin propio del autor en `plugin/` (el plugin NemoChonk nativo de Radiance 2.12.0 no reconoce el archivo con doble drafter). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks. A 500k de prompt, latencia de primer token de 70 s (8-bit) / 72 s (4-bit y 3-bit); a 1M, 200 s para leer el prompt. Salida de 118-250 tok/s según escenario.
- Potencia: el autor recomienda medir con tarjetas limitadas a 210 W; con el valor por defecto (300 W) se espera entre 10% y 25% más de rendimiento, sin cifra medida.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic (base, synthetic0x) | 95B | 7B | 1M | BF16/FP8 según repo base | mistral-5-ecosystem-open-weight-license | HF (synthetic0x) |
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95B | 7B | 1M | no disponible | licencia Mistral | HF (mistralai) |
| NemoChonk-Nano-95B-A7B-DFlash2 (tlwu) | 95B | 7B | 1M | no disponible | no disponible | HF (tlwu) |
| Este modelo (R9700 builds) | 95B | 7B | 1M | IQ8R / IQ4R-V4 / IQ3R-V4 | mistral-5-ecosystem-open-weight-license | HF (NeuralNotwerk) |

La comparación cuantitativa de calidad (benchmarks) con modelos alternativos no disponible. La diferencia funcional frente a sus bases es que este build integra dos drafters especulativos (MTP y DFlash2) en un único archivo y aporta cuantización GPTQ calibrada para ROCm/RDNA4, mientras que los modelos base se distribuyen sin esa calibración ni doble drafter.

## Limitaciones y advertencias

- Licencia: `mistral-5-ecosystem-open-weight-license` (license: other). Es necesario leer `LICENSE.md` antes de uso comercial; la información disponible no detalla las cláusulas.
- Estado de la herramienta: el repo upstream de Radiance en Codeberg no era accesible en diciembre de 2026; el enlace de descarga apunta a una copia no oficial en GitHub. El plugin necesario para el archivo de doble drafter está en `plugin/` dentro del repo.
- Requiere plugin: Radiance 2.12.0 de serie no carga correctamente el archivo con dos drafters; el plugin NemoChonk propio no lo reconoce.
- Sesgos: el modelo está abliterado ("uncensored"), lo que implica que no rechaza peticiones dañinas o sensibles. Es un riesgo importante en producción interactiva.
- Riesgo de alucinación: no hay datos cuantitativos; el comportamiento de un MoE abliterado y cuantizado puede incrementar la tasa de salidas erróneas frente al modelo original, especialmente en 3-bit.
- Deriva de cuantización: el build 3-bit se desvía aproximadamente el doble del original que los builds 8-bit y 4-bit, según el autor.
- Limitación de idiomas: no disponible en la información; no se garantiza soporte multilingüe más allá de lo heredado de Mistral.
- La prueba de 1M tokens es de tipo "needle" (recuperación de datos puntuales) y, como advierte el propio autor, no demuestra razonamiento correcto a un millón de tokens.
- El rendimiento en la información disponible se midió con dos R9700 a 210 W; en otras configuraciones o sin límite de potencia los números pueden variar. Otro trabajo se ejecutaba en las mismas tarjetas durante los tests de 4-bit y 3-bit, por lo que las diferencias pequeñas entre builds son ruido.
- Despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración con pipelines estándar.
- Tamaño del repo (167 GB) exige almacenamiento considerable para descargar los tres archivos.

## Enlaces

- Hugging Face del modelo: [NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700](https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700)
- Modelo base (Heretic): [synthetic0x/NemoChonk-Nano-95B-A7B-Heretic](https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic)
- Modelo original (Mistral Preview): [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- Drafter DFlash2: [tlwu/NemoChonk-Nano-95B-A7B-DFlash2](https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2)
- Repositorio Radiance (upstream, Codeberg, no accesible en dic-2026): `codeberg.org/StillDeadcode/radiance`
- Copia de Radiance en GitHub (no oficial): [NeuralNotwerk/StillDeadcode-Radiance](https://github.com/NeuralNotwerk/StillDeadcode-Radiance)
