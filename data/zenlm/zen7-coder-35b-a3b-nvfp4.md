# zenlm/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B · NVFP4 es un modelo especializado en programación e ingeniería de software, publicado por zenlm (con el respaldo de Hanzo AI y Zoo Labs Foundation). Forma parte de la familia Zen 7 y se distribuye como una versión cuantizada en NVFP4 (formato FP4 de 4 bits con escala de precisión bloqueo de NVIDIA) del modelo base `zenlm/zen7-35b-a3b-nvfp4`. La arquitectura es MoE (mixture of experts) de tipo Qwen4, con 35B de parámetros totales y 3B activos por token, lo que permite un coste de inferencia reducido pese al tamaño total.

El modelo emplea innovaciones de atención y recurrencia propias de la familia Zen 7, como gated-deltanet y QSA, e incorpora pesos de recurrencia adicionales. Soporta modalidad image-text-to-text, lo que lo hace adecuado para tareas de programación que incluyan capturas, diagramas o documentación visual. Su licencia Apache-2.0 permite uso comercial.

Es relevante ahora porque combina una ventana de contexto declarada de 1.048.576 posiciones con cuantización FP4 de vanguardia, algo poco común en modelos de código abierto para software engineering. Ahora bien, la model card advierte explícitamente de que el límite de posiciones no garantiza la calidad de recuperación a esa longitud, y que las certificaciones de formato emparejado y los benchmarks específicos de esta build NVFP4 no están verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts) con atención gated-deltanet y QSA; pesos de recurrencia adicionales; 40 capas; `ple_layer_ids = [2]`; 8 expertos enrutados por token sobre 256 |
| Parametros totales | 35B (según el sufijo 35b-a3b del nombre; recuento sin verificar por Hugging Face) |
| Parametros activos | 3B (según el sufijo 35b-a3b; sin verificar) |
| Longitud de contexto | 1.048.576 posiciones (configuración declarada; la model card advierte que el límite no implica calidad de recuperación) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits con cuantización por bloque, ModelOpt); la build NVFP4 es la publicada, y el tag `8-bit`/`modelopt` aparece en los metadatos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, índice con 124.267 nombres de tensor; 46.877.916.132 bytes de pesos + 24.549.824 bytes de pesos de recurrencia); archivo `zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

El modelo se basa en la configuración Qwen4 MoE: 40 capas, 256 expertos enrutados con 8 activos por token, `ple_layer_ids = [2]` y una ventana declarada de 1.048.576 posiciones. La atención incorpora mecanismos de la familia Zen 7, en concreto gated-deltanet (una variante de atención recurrente/lineal tipo delta net con compuertas) y QSA, además de pesos de recurrencia adicionales almacenados en un safetensors aparte (24.549.824 bytes). El empaquetado registra 57 tensores fusionados en el paquete especializado de Coder.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o fine-tuning de instrucciones. La model card no documenta el proceso de entrenamiento ni metodologías de alineación. Tampoco hay evidencia de que las técnicas de decodificación especulativa estén habilitadas por defecto. La cuantización a NVFP4 se realizó presumiblemente con NVIDIA ModelOpt (el tag `modelopt` aparece en metadatos), pero la model card no descrive el pipeline de cuantización.

## Capacidades

- Generación de texto y razonamiento en tareas de programación e ingeniería de software.
- Generación, explicación, revisión y corrección de código (tags `coding`, `software-engineering`).
- Modalidad image-text-to-text: puede procesar imágenes junto con texto (útil para capturas de pantalla, diagramas o documentación visual de software).
- Soporte de conversación multi-turno (`conversational`).
- Capacidad multilingüe limitada al inglés (`en`).
- No se documenta tool calling, function calling, modo thinking/razonamiento extendido, audio ni visión más allá del pipeline image-text-to-text.

## Casos de uso

- Asistente de código en el IDE: el modelo puede generar y autocompletar código en contexto largo (hasta 1.048.576 posiciones declaradas) para repositorios completos, al estar especializado en programación.
- Revisión automática de pull requests: con contexto amplio, puede leer múltiples ficheros de un cambio y comentar bugs, estilo o riesgos de seguridad en un solo pase.
- Explicación de capturas y diagramas: gracias al pipeline image-text-to-text, puede interpretar diagramas de arquitectura o pantallazos de errores y proponer correcciones.
- Generación de tests y documentación técnica: a partir de código fuente y descripciones en inglés, puede producir suites de pruebas unitarias y documentación.
- Migración y refactorización de código legacy: su ventana de contexto permite cargar módulos completos y reescribirlos manteniendo coherencia.
- Despliegue en entornos con restricción de memoria: al activar solo 3B parámetros por token y estar cuantizado a FP4, puede servir a mayor throughput en GPU de gama alta y consumer de gama alta que un modelo denso de 35B.
- Asistente de preguntas sobre bases de código internas: con indexado y prompts de contexto largos, puede responder preguntas sobre un monorrepo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los informes de cualificación de infraestructura (Metal y ROCm) no establecen un benchmark para esta build NVFP4 concreta, y que la certificación de formato emparejado permanece sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización NVFP4 (4 bits por peso), los pesos de 35B ocupan del orden de 17-20 GB (sin contar overhead de KV cache ni runtime). No se proporciona una cifra oficial verificada.
- GPU recomendadas: GPUs con soporte nativo de NVFP4 (arquitecturas NVIDIA Blackwell, como B100/B200/RTX 50) ofrecen el máximo rendimiento. GPUs Hopper (H100/H200) y Ada (RTX 4090/6000 Ada) pueden servir el modelo con kernels de cuantización compatibles, aunque con menor eficiencia.
- Cabe en consumer GPU de gama alta: RTX 4090 (24 GB) o RTX 5090 si el runtime NVFP4 está disponible. En GPUs de 16 GB puede ser ajustado; en 8-12 GB probablemente no sin técnica de offload adicional.
- Opciones de despliegue: `transformers` (biblioteca declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta build NVFP4. El informe de infraestructura cita MLX 8-bit (Metal) y ROCm, pero sin certificar esta build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zen 7 Coder 35B-A3B · NVFP4 | 35B totales / 3B activos | 1.048.576 (declarado) | Apache-2.0 | Cuantizado NVFP4, modalidad image-text-to-text, especializado en código |
| Qwen2.5-Coder-32B | 32B densos | 32.768 | Apache-2.0 | Denso, sin MoE, ampliamente soportado (vLLM, llama.cpp) |
| DeepSeek-Coder-V2-Lite | 16B totales / 2.4B activos | 128.000 | MIT (código) | MoE, contexto 128K, sin cuantización FP4 oficial |
| Qwen3-Coder (familia) | variable (30B-A3B y otros) | hasta 256.000 | Apache-2.0 | MoE con 3B activos, amplio soporte de runtime |

La ventaja diferencial de este modelo frente a los anteriores es la combinación de ventana de contexto declarada de 1M, cuantización NVFP4 y pipeline image-text-to-text. La desventaja principal es la falta de benchmarks publicados y de certificación de la build cuantizada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenar principalmente en inglés, es esperable sesgo hacia contenido técnico en inglés.
- Riesgo de alucinación: el límite de contexto de 1.048.576 posiciones declarado no garantiza la calidad de recuperación sobre esa longitud; la model card lo advierte de forma explícita. En tareas de código esto puede manifestarse como referencias a APIs inexistentes.
- Limitaciones de idioma: solo inglés (`en`) según los metadatos; el soporte multilingüe no está verificado.
- Licencia: Apache-2.0, que permite uso comercial, pero se debe revisar el fichero `NOTICE` para atribuciones adicionales.
- Caveats de producción: el manifiesto de release (`zen_release_manifest.json`) contiene checksums de `config.json` que no coinciden con los archivos actuales, lo que impide vincular los ficheros publicados a esa etiqueta de release. La certificación de formato emparejado (paired-format) permanece sin verificar. Los informes de infraestructura Metal y ROCm no cubren esta build NVFP4.
- Requiere verificar la integridad descargando y ejecutando `shasum -a 256 -c SHA256SUMS`; se recomienda fijar `--revision` a un commit concreto.
- Es un modelo cuantizado NVFP4: la pérdida de calidad respecto al modelo base no está medida ni documentada.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Licencia: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/LICENSE
- Atribuciones (NOTICE): https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/NOTICE
- Checksums: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
