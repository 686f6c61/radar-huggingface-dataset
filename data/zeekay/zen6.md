# zeekay/zen6

## Resumen
Zen 6 27B (edición NVFP4 y FP8 de Zach Kelling) es un modelo de lenguaje y visión multimodal de tipo denso con 27.000 millones de parámetros, derivado mediante ajuste fino del modelo canónico zenlm/zen6. Lo publica zeekay como edición personal de investigación, mientras que la autoría original corresponde a Hanzo AI, Inc. y la Zoo Labs Foundation. El modelo resuelve tareas de comprensión y generación conjunta de imagen y texto (pipeline image-text-to-text), con soporte conversacional y multilingüe en inglés, chino y otros idiomas.

Su relevancia actual radica en el empaquetado: incluye cuantización mixta NVFP4/FP8 generada con ModelOpt (193 módulos NVFP4 y 208 módulos FP8), pensada para GPUs NVIDIA de arquitectura Blackwell, y se distribuye junto a un modelo borrador de decodificación especulativa denominado DFlash2. La arquitectura declara 64 capas de texto del tipo Zen 6 Hybrid Gated DeltaNet, un codificador de visión integrado y una longitud máxima de 262.144 posiciones, lo que lo sitúa en la gama de contexto largo multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Hybrid Gated DeltaNet, 64 capas de texto, codificador de visión integrado |
| Parametros totales | 27B (denominación del modelo; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 posiciones |
| Tipos de cuantizacion | NVFP4 y FP8 en precisión mixta (ModelOpt: 193 módulos NVFP4, 208 módulos FP8) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2.194 tensores en 3 shards; 21.921.697.280 bytes) + borrador especulativo dflash2/model.safetensors (3.848.817.896 bytes) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura híbrida denominada Zen 6 Hybrid Gated DeltaNet con 64 capas de texto, combinada con un codificador de visión integrado que habilita la entrada de imagen y texto. La ventana de contexto máxima declarada en config.json es de 262.144 posiciones. Se trata de un modelo denso de 27B parámetros, sin mezcla de expertos.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Esta edición concreta es un ajuste fino (finetune) del modelo base zenlm/zen6, empaquetado con cuantización mixta NVFP4/FP8 mediante ModelOpt y acompañado de un borrador DFlash2 para decodificación especulativa, orientado a GPUs NVIDIA Blackwell. Los pesos principales se reparten en tres shards safetensors.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión multimodal de imagen y texto (pipeline image-text-to-text).
- Capacidades multilingües en inglés, chino y otros idiomas.
- Soporte de contexto largo de hasta 262.144 posiciones.
- Decodificación especulativa mediante el borrador DFlash2 incluido en el repositorio.
- Compatibilidad declarada con motores de servicio como vLLM, SGLang y Hanzo Engine.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio o modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso
- Análisis de documentos extensos con imágenes: el modelo puede procesar manuales, informes o contratos de hasta 262.144 posiciones junto con figuras o capturas, lo que permite responder preguntas sobre documentos largos sin trocear el contexto.
- Asistente de atención al cliente multimodal: gestiona conversaciones multi-turno en inglés y chino e incorpora imágenes enviadas por el usuario (capturas de error, fotos de producto) para resolver incidencias.
- Generación de descripciones y alt-text accesible: dado su codificador de visión y su salida en varios idiomas, sirve para etiquetar imágenes en catálogos o repositorios de contenido.
- Servicio de inferencia en GPUs Blackwell: el empaquetado NVFP4/FP8 y el borrador DFlash2 permiten desplegar el modelo con vLLM o SGLang en infraestructura NVIDIA de última generación, reduciendo el uso de memoria frente a precisión completa.
- Investigación en decodificación especulativa: el repositorio incluye el borrador DFlash2 separado, lo que facilita experimentar con técnicas de aceleración de inferencia y comparar latencias.
- Procesamiento de documentos financieros o técnicos bilingües: combina contexto largo y multilingüismo para extraer datos de informes en inglés y chino con tablas o gráficos incrustados.
- Prototipado de aplicaciones de visión y lenguaje: al estar bajo licencia Apache-2.0, es adecuado para pruebas de concepto y desarrollos comerciales con atribución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: los pesos principales ocupan 21.921.697.280 bytes (aproximadamente 20,4 GiB) y el borrador DFlash2 unos 3.848.817.896 bytes (aproximadamente 3,6 GiB), según el tamaño de los archivos del repositorio. La VRAM total en inferencia será mayor por la caché KV y las activaciones, que no se cuantifican en la información disponible.
- GPU recomendadas: GPUs NVIDIA con soporte de NVFP4 y FP8, en particular arquitectura Blackwell, según los tags y la model card; no se detallan modelos concretos.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: vLLM (`vllm serve zeekay/zen6 --trust-remote-code`), Hanzo Engine (`hanzo-engine serve -m zeekay/zen6 --port 36900`) y SGLang (mencionado en los tags). Existen ediciones alternativas zenlm/zen6-mlx (Apple Silicon) y zenlm/zen6-gguf (GGUF ternario) para otros entornos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna del mismo proyecto, existen las ediciones zenlm/zen6-mlx para Apple Silicon y zenlm/zen6-gguf en GGUF ternario, orientadas a hardware distinto. No consta información cuantitativa comparativa con otros modelos de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zeekay/zen6 | 27B (sin verificar) | 262.144 | Apache-2.0 | Hugging Face (esta edición) |
| zenlm/zen6-mlx | no disponible | no disponible | no disponible | Hugging Face |
| zenlm/zen6-gguf | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Recuento de parámetros sin verificar: Hugging Face indica que el número de parámetros no está comprobado, por lo que el tamaño de 27B no debe tomarse como dato confirmado.
- Singla de descargas y likes: 0 descargas y 0 likes en el momento de la consulta, y creado el 2027-01-01; se trata de una edición de investigación reciente y sin validación de la comunidad.
- Dependencia de Blackwell: la cuantización NVFP4/FP8 está pensada para GPUs NVIDIA con arquitectura Blackwell; en otro hardware no es utilizable tal cual, aunque existen ediciones alternativas (MLX, GGUF).
- Es un fork personal de investigación: no es la versión canónica (zenlm/zen6) y puede divergir en calidad o soporte.
- Riesgo de alucinación: no se documentan tasas ni evaluaciones de fiabilidad; el modelo no incluye benchmarks publicados.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Idiomas: cobertura declarada en inglés, chino y multilingüe; el grado de calidad en castellano no está documentado y no debe asumirse.
- Requiere `--trust-remote-code` en vLLM: implica ejecutar código no auditado del repositorio.
- Licencia Apache-2.0: permite uso comercial con atribución; hay que revisar el NOTICE para atribuciones de terceros.
- Verificación de integridad: el repositorio incluye SHA256SUMS, pero no hay datos de auditoría externa de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zeekay/zen6
- Modelo base: https://huggingface.co/zenlm/zen6
- Edición Apple Silicon MLX: https://huggingface.co/zenlm/zen6-mlx
- Edición GGUF ternaria: https://huggingface.co/zenlm/zen6-gguf
- SHA256SUMS: https://huggingface.co/zenlm/zen6/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6/raw/main/LICENSE
- NOTICE y atribuciones: https://huggingface.co/zenlm/zen6/raw/main/NOTICE
- Web de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- Perfil de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
