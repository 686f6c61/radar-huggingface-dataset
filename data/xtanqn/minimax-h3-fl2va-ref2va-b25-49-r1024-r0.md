# xtanqn/MiniMax-H3-fl2va-ref2va-b25-49-r1024-r0

## Resumen

MiniMax-H3-fl2va-ref2va-b25-49-r1024-r0 es un derivado del modelo de generación de vídeo MiniMax-H3 desarrollado por MiniMax AI, publicado en Hugging Face por el usuario xtanqn. No se trata de un modelo entrenado desde cero ni de un ajuste fino con LoRA, sino de una fusión a nivel de tensores de los dos checkpoints oficiales de MiniMax-H3: el pipeline fl2va (keyframes de primer y último fotograma, calidad de imagen y audio) y el pipeline ref2va (control mediante imagen, vídeo y audio de referencia). El resultado es un checkpoint autocontenido que transporta ambas capacidades en un único archivo.

El identificador del repositorio codifica el método de fusión concreto: la variante b25-49 sustituye únicamente las proyecciones AdaLN de los bloques 25 a 49 por las de ref2va, manteniendo el tronco (atención y MLP) byte a byte idéntico a fl2va. El sufijo r1024 y r0 hacen referencia a otras dos variantes de la misma familia (inyección delta de rango 1024 y rango completo), que se describen en la model card pero no forman parte de este artefacto concreto. El modelo se distribuye en formato fp8_scaled para ComfyUI y ocupa unos 19,5 GB en disco, con una huella en VRAM de aproximadamente 10 GB en inferencia.

La relevancia de esta publicación es práctica: permite a usuarios de ComfyUI disponer de un único checkpoint que preserva la calidad nativa de fl2va e incorpora de forma gradual la capacidad de referencia de ref2va, sin necesidad de cargar dos modelos ni de aplicar cargadores personalizados. Está pensado para experimentación y comparación de niveles de inyección de referencia en pipelines de generación de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión híbrido (fusión de checkpoints MiniMax-H3 fl2va y ref2va); detalles internos de la arquitectura no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8_scaled (F8_E4M3 con weight_scale por tensor, escala = max(\|W\|)/448); tensores no cuantizados (adaln_proj, RMSNorm, bias) en precisión original |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | fp8_scaled en formato comfy_quant de ComfyUI; tamaño del repo 125,7 GB, cada tier ~19,5 GB |

## Arquitectura y entrenamiento

El modelo es un derivado construido por fusión de pesos a nivel de tensor, no por entrenamiento ni por LoRA. La base es el checkpoint fl2va de MiniMax-H3 y la fuente de capacidad es ref2va. En la variante b25-49 se reemplazan exclusivamente las proyecciones de modulación AdaLN (`adaln_proj.linear.*`) de los bloques 25 a 49 por las de ref2va; el tronco (atención y MLP) permanece byte a byte idéntico a fl2va. Según las mediciones del autor, fl2va y ref2va son más del 97 % idénticos a nivel de bits, y las diferencias reales se concentran en las proyecciones AdaLN y en el tronco.

La familia de variantes AdaLN (b15, b20, b25-49, b30) comparte el mismo método y solo cambia el bloque de inicio de la sustitución: cuanto menor es el bloque inicial, más bloques se inyectan desde ref2va y mayor es la capacidad de referencia, a costa de alejarse de la orientación nativa de fl2va. Las otras dos variantes principales de la colección, r1024 y r0, emplean fusión delta de tensor completo (`fl2va + rank1024(ref2va−fl2va)` y `fl2va + (ref2va−fl2va)` respectivamente) y no forman parte de este repositorio concreto. No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generación de vídeo con keyframes de primer y último fotograma (pipeline fl2va).
- Control de calidad de imagen y de audio dentro del pipeline de generación.
- Control mediante imagen de referencia (reference-image driving).
- Control mediante vídeo de referencia (reference-video driving).
- Control mediante audio de referencia (reference-audio driving).
- Inyección de referencia graduable: la variante b25-49 ofrece una mejora de referencia moderada preservando la calidad nativa de fl2va.
- Intercambiabilidad de tiers: las variantes de la familia comparten el mismo layout de claves y formato de cuantización, por lo que pueden sustituirse directamente.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe.

## Casos de uso

- Generación de vídeo con interpolación de keyframes: el pipeline fl2va permite especificar el primer y el último fotograma y generar la secuencia intermedia, útil para animación de storyboards y previsualización de planos.
- Control de estilo mediante imagen de referencia: la inyección AdaLN de ref2va en los bloques 25 a 49 permite guiar la apariencia del vídeo generado con una imagen de referencia sin perder la calidad de fl2va, adecuado para mantener coherencia visual entre planos de una misma pieza.
- Transferencia de movimiento desde vídeo de referencia: el pipeline ref2va admite vídeo de referencia, lo que permite reproducir patrones de movimiento en un nuevo contenido generado.
- Sincronización con audio de referencia: la capacidad ref2va sobre audio permite condicionar la generación a una pista de audio, útil en doblaje visual o generación de contenido musical.
- Evaluación comparativa de niveles de referencia: al compartir layout de claves con b15, b20 y b30, el checkpoint sirve para comparar sistemáticamente cuánta capacidad de referencia conviene inyectar en un flujo de producción.
- Prototipado en ComfyUI: al cargarse con el nodo estándar Load Diffusion Model y ocupar unos 10 GB de VRAM en inferencia, es viable en estaciones de trabajo con GPU de gama alta para iterar rápidamente sobre prompts y referencias.
- Despliegue en hardware Volta: el autor lo ha probado en NVIDIA V100 con el nodo ComfyUI-MiniMaxH3-SolAttn-V100, lo que permite reutilizar infraestructura de generación más antigua sin FP8 nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente métricas proxy a nivel de peso y latente de vídeo, no comparables con benchmarks estándar:

| Metrica proxy | Valor |
|---|---|
| Similitud bit a bit fl2va vs ref2va | >97 % |
| Diferencia de tronco en b25-49 respecto a fl2va | cero |
| Similitud coseno tier AdaLN (comunidad xmarre, dimensión vídeo-ref) | ≈0,505 |
| Similitud coseno tier delta rank-1024 (dimensión vídeo-ref) | ≈0,691 |
| Similitud coseno dimensión fotorrealista (AdaLN → delta) | 0,678 → 0,875 |

## Requisitos de hardware

- VRAM estimada en inferencia: ~10 GB con pesos fp8_scaled (cada tier ocupa ~19,5 GB en disco).
- Probado de forma estable en NVIDIA V100 (Volta, SM 7.0); al no tener FP8 nativo, los pesos fp8 se desquantizan a FP16 en cómputo y se ejecutan en Tensor Cores FP16.
- GPU Ada y Blackwell (series RTX 40 y 50) soportan multiplicación de matrices FP8 de forma nativa, con mejor rendimiento.
- Cabe en GPU de consumo con al menos 10-12 GB de VRAM efectiva, aunque no se especifican modelos concretos probados más allá de la V100.
- Despliegue mediante ComfyUI con el nodo estándar Load Diffusion Model; se recomienda el nodo ComfyUI-MiniMaxH3-SolAttn-V100 (FP16Safe + atención dispersa) para V100.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-fl2va-ref2va-b25-49-r1024-r0 | no disponible | no disponible | Fusión AdaLN parcial (bloques 25-49) de fl2va y ref2va | minimax-h3-community-license-agreement | Hugging Face, ~6.748 descargas |
| MiniMax-H3 fl2va (oficial) | no disponible | no disponible | Keyframes primer/último fotograma, calidad de imagen y audio | licencia oficial MiniMax-H3 | Hugging Face (MiniMaxAI) |
| MiniMax-H3 ref2va (oficial) | no disponible | no disponible | Control por imagen, vídeo y audio de referencia | licencia oficial MiniMax-H3 | Hugging Face (MiniMaxAI) |
| Variantes b15 / b20 / b30 (misma familia) | no disponible | no disponible | Sustitución AdaLN desde bloque 15, 20 o 30 | minimax-h3-community-license-agreement | Repositorios del mismo autor |

## Limitaciones y advertencias

- Es un derivado por fusión de pesos, no un modelo entrenado: su comportamiento hereda los sesgos y limitaciones de los checkpoints oficiales de MiniMax-H3.
- La calidad final debe juzgarse con comparaciones de generación reales; las métricas de la model card son proxies a nivel de peso y latente, no evaluaciones humanas.
- La variante b25-49 es la de inyección de referencia más superficial de la familia AdaLN: si se necesita capacidad de referencia fuerte, habrá que recurrir a b15, b20, r1024 o r0.
- Licencia minimax-h3-community-license-agreement: es necesario revisar el texto completo antes de cualquier uso comercial; no es una licencia de código abierto estándar.
- El formato fp8_scaled está pensado para ComfyUI; su uso fuera de ese ecosistema requiere conversión y puede degradar la fidelidad de los pesos.
- El tamaño del repositorio (125,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- No se dispone de información sobre idiomas soportados, sesgos específicos ni tasas de alucinación del modelo base.
- La fecha de creación del repositorio (2026-09-07) y la de actualización (2026-12-07) deben contrastarse con el estado actual del proyecto antes de fijar una versión en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xtanqn/MiniMax-H3-fl2va-ref2va-b25-49-r1024-r0
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Nodo de ComfyUI recomendado para V100: ComfyUI-MiniMaxH3-SolAttn-V100 (referenciado en la model card, sin URL directa en la información proporcionada)
- Licencia: archivo LICENSE dentro del repositorio (license_link: LICENSE)
