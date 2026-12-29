# WaveCut/Ternary-Bonsai-2-27B-NInfer-v3

## Resumen

Ternary Bonsai 2 27B NInfer v3 es un artefacto de inferencia empaquetado en formato propietario `.ninfer` (v3) que contiene el modelo ternario Ternary Bonsai 2 27B, publicado por el usuario WaveCut sobre el modelo base de PrismML. El paquete integra en un único fichero de 8,87 GiB las proyecciones ternarias del modelo de 27B, una cabeza de predicción especulativa MTP (Multi-Token Prediction), un adaptador DFlash2 de z-lab, una cabeza de propuestas recortada al top 131.072 de tokens y el torre de visión de Qwen3.8-27B, lo que permite ejecutar la familia completa mediante decodificación especulativa en GPUs NVIDIA domésticas.

El modelo resuelve un problema concreto de despliegue: comprimir un transformer de 27B con cuantización ternaria (2 bits por peso con una escala FP16 por cada 128 columnas) hasta caber en tarjetas como RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000, manteniendo capacidades multimodales de imagen-texto-a-texto. La relevancia actual radica en que este artefacto solo funciona con el fork NInfer-all de iamwavecut (NInfer upstream rechaza el tipo `t2_g128_fp16` y el atributo auxiliar `hadamard_signs`), por lo que es un ejemplo de ecosistema de inferencia alternativo no compatible con llama.cpp ni vLLM.

La información disponible no detalla la longitud de contexto, los parámetros totales ni el número de tokens de entrenamiento; la model card solo menciona una ventana de 262.144 tokens al referirse al modo de un solo flujo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN (atención lineal/gated delta net), 64 capas; proyecciones ternarias 2-bit más escalas FP16 por grupo de 128 columnas; rotación Hadamard |
| Parámetros totales | Modelo etiquetado como 27B; número exacto no disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 262.144 tokens (mencionado en la model card) |
| Tipos de cuantización | Ternaria `t2_g128_fp16` (2 bits + escala FP16 por 128 columnas), Q8 para cabeza MTP y proyección QKV del adaptador DFlash2, Q4 para el adaptador DFlash2, BF16/FP32 para controles GDN, normas, convolución, `A_log` y `dt_bias` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 9.520.051.456 bytes / 8,87 GiB); modelos base en GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2 27B, un transformer de 64 capas con módulos de atención lineal del tipo GDN (que la model card describe con controles A/B, normas, convolución, `A_log` y `dt_bias` restaurados desde convenciones de exportación de llama.cpp). Las proyecciones de texto, la cabeza de salida y el embedding de tokens están representados con el formato ternario `t2_g128_fp16` de PrismML: filas ternarias cuantizadas a 2 bits con una escala FP16 por cada 128 columnas y rotación Hadamard. Cada proyección incorpora el vector de signos de su anchura de entrada, que el motor aplica al reconstruir cada fila de token recolectada con los signos del ancho oculto.

El artefacto añade tres componentes sobre el modelo base. Primero, la cabeza MTP de ProCreations/Ternary-Bonsai-2-27B-MTP, resultado de afinar la cabeza de Qwen3.8-27B sobre características congeladas de Bonsai 2, almacenada en Q8. Segundo, el adaptador DFlash2 de z-lab entrenado contra Bonsai 2, en Q4 con la proyección QKV fusionada en Q8. Tercero, una cabeza de propuestas derivada de las filas ternarias de la propia cabeza de salida, restringida a los 131.072 tokens más frecuentes según el ranking de NInfer y copiada byte a byte con la rotación de la cabeza. La torre de visión corresponde al Qwen3.8-27B estándar y la plantilla de chat es la `qwen3_8.jinja` fijada por NInfer. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de hasta 262.144 tokens según la model card.
- Capacidad de imagen-a-texto (pipeline `image-text-to-text`), con torre de visión heredada de Qwen3.8-27B.
- Decodificación especulativa nativa a través de dos mecanismos: cabeza MTP (4 tokens predichos por paso) y adaptador DFlash2.
- Modo de cabeza de propuestas restringida (por defecto, sobre los 131.072 tokens más frecuentes) o cabeza completa mediante `--full-draft-head`.
- Sinais de plantilla de chat Qwen3.8 integrados en el artefacto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- **Asistente multimodal en RTX 4090 o RTX 5090**: el paquete integra la torre de visión de Qwen3.8-27B y el modelo ternario 27B en 8,87 GiB, lo que permite ejecutar instrucciones sobre imágenes y texto en una única GPU de consumo con 24 GB o 32 GB de VRAM, algo inalcanzable con el modelo en media precisión.
- **Procesamiento de documentos largos**: la ventana de 262.144 tokens permite cargar informes completos, expedientes o manuales extensos en una sola pasada; el formato ternario con escalas FP16 cada 128 columnas reduce la huella de memoria sin recurrir a cuantización de 4 bits.
- **Generación de texto acelerada con decodificación especulativa**: las cabezas MTP y DFlash2 integradas en el propio fichero permiten activar decodificación especulativa sin descargar modelos drafter separados, con una mejora documentada del 4% para MTP cuando se usa la cabeza de propuestas recortada.
- **Servidores de código abierto con licencia permisiva**: la licencia Apache 2.0 del artefacto permite redistribuir y desplegar internamente el modelo en entornos corporativos siempre que se cumplan las condiciones de atribución.
- **Investigación en cuantización ternaria**: el paquete expone la combinación exacta de cuantización `t2_g128_fp16` con rotación Hadamard y cómo se aplica a embeddings, proyecciones y cabeza de salida, útil para reproducir y comparar esquemas de cuantización extremadamente agresivos.
- **Ajuste fino sobre características del modelo ternario**: la cabeza MTP fue afinada sobre características congeladas de Bonsai 2, lo que demuestra que se pueden entrenar adaptadores sobre el modelo sin tocar los pesos ternarios; sirve como referencia para añadir clasificadores o adaptadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el fichero pesa 8,87 GiB y contiene el modelo completo (texto, visión, MTP, DFlash2 y cabeza de propuestas). Además del peso, hay que reservar memoria para caché KV y activaciones, que no están cuantificadas en la información disponible; con ventana de 262.144 tokens la caché KV escalará con la profundidad de contexto usada.
- **GPUs recomendadas**: la model card etiqueta explícitamente RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. El fork NInfer-all se ejecuta en GPUs NVIDIA desde Pascal hasta Blackwell.
- **Compatibilidad con consumer GPU**: sí, en las tarjetas mencionadas; el tamaño de 8,87 GiB cabe en cualquier GPU con 12 GB o más, siempre que la caché KV no exceda el margen disponible.
- **Opciones de despliegue**: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), disponible como binario de GitHub Releases o como imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). El NInfer upstream no admite este artefacto; llama.cpp y vLLM no soportan el formato `.ninfer`.
- **Latencia y throughput**: no disponibles como cifra absoluta. La model card indica que MTP decodifica un 4% más rápido a través de la cabeza de propuestas recortada, con la misma tasa de aceptación de borradores, y que DFlash2 no muestra mejora medible en ese modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer v3 | 27B, cuantización ternaria | 262.144 tokens | Apache 2.0 | `.ninfer` v3, solo NInfer-all | Incluye MTP, DFlash2 y torre de visión en un único fichero |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | No disponible | No disponible | GGUF | Modelo base GGUF del que parte el artefacto; ejecutable con llama.cpp y motores compatibles GGUF |
| ProCreations/Ternary-Bonsai-2-27B-MTP | Cabeza MTP sobre 27B | No disponible | No disponible | safetensors | Solo la cabeza MTP, requiere el modelo base |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | Adaptador DFlash2 | No disponible | No disponible | No disponible | Solo el adaptador, requiere el modelo base |

La comparativa con alternativas fuera de la familia Bonsai (por ejemplo, otros 27B en 4 bits o cuantizaciones ternarias de terceros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Solo funciona con NInfer-all**: la model card es explícita en que NInfer upstream rechaza el fichero; el tipo `t2_g128_fp16` y el atributo `hadamard_signs` solo existen en el fork. No hay soporte para llama.cpp, vLLM, TGI ni Ollama.
- **Dependencia de un proyecto mantenido por un solo desarrollador**: la model card indica que los alquileres de GPU se pagan de su bolsillo y que buscan patrocinadores, por lo que el mantenimiento a largo plazo es incierto.
- **Cuantización ternaria agresiva**: la representación `t2_g128_fp16` reduce severamente la precisión respecto a BF16; no se han publicado benchmarks de degradación en la información disponible, por lo que los riesgos de alucinación y de pérdida de calidad en tareas complejas no están cuantificados.
- **Contexto de 262.144 tokens sin cuantización de caché KV documentada**: la memoria de la caché KV en contexto largo puede superar la VRAM disponible en tarjetas de consumo; la información no aclara si existe cuantización de KV.
- **Capacidades de tool calling y agentes no documentadas**: no se confirma en la ficha si el modelo soporta function calling o flujos multi-paso, lo que limita su uso en pipelines de agentes.
- **Idiomas no especificados**: la etiqueta de idiomas es "no disponibles", por lo que el soporte multilingüe debe validarse antes de usarse en producción.
- **Licencia Apache 2.0 del artefacto, no la del modelo base**: el modelo base y los componentes reutilizados (tronco de Qwen3.8-27B, adaptador DFlash2) tienen licencias propias que no se detallan en la ficha y deben verificarse antes de un uso comercial.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3)
- [NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Commit de referencia 2172a598](https://github.com/iamwavecut/ninfer-all/commit/2172a598)
- [NInfer upstream](https://github.com/Neroued/ninfer)
- [Modelo base Ternary-Bonsai-2-27B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf)
- [Cabeza MTP](https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP)
- [Adaptador DFlash2](https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2)
- [Contacto del autor para patrocinios](https://selit.ski/#contact)
