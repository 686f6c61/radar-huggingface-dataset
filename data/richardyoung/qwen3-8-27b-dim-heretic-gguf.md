# richardyoung/Qwen3.8-27B-DiM-heretic-GGUF

## Resumen

Qwen3.8-27B-DiM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen3.8-27B-DiM-heretic, un fine-tune de la familia Qwen3.8 con 26.895.998.464 parametros (aproximadamente 26,9 mil millones). Lo publica el usuario richardyoung en Hugging Face y esta pensado para su uso con llama.cpp y Ollama, lo que permite ejecutarlo en hardware de consumo. El modelo se distribuye bajo licencia Apache 2.0, aunque el repositorio esta restringido y requiere aceptar condiciones de acceso.

La particularidad del modelo es su naturaleza "heretic" y "abliterated": se ha sometido a un proceso de abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir las negativas del modelo a responder peticiones. Esto lo orienta a investigacion sobre alineamiento, robustez y comportamiento de modelos, no a despliegues de produccion sin supervisión. El autor lo etiqueta explicitamente como "research" y "uncensored".

La cuantizacion emplea imatrix (matriz de importancia) para preservar la calidad en precisiones reducidas. El modelo solo declara soporte de ingles. El contexto, la composicion del dataset de entrenamiento y los detalles del proceso de abliteracion no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de la familia Qwen3.8 con aproximadamente 26,9 mil millones de parametros, presumiblemente un transformer decoder-only, aunque la model card no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.). Sobre ese base se ha aplicado un proceso de abliteracion que elimina la direccion de rechazo en las activaciones, dando lugar a la variante "heretic". No se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La innovacion tecnica destacable es la cuantizacion con imatrix, que pondera la importancia de cada peso durante la cuantizacion para minimizar la perdida de calidad respecto al modelo en precision completa. El resultado se empaqueta en GGUF, el formato nativo de llama.cpp, lo que habilita inferencia en CPU, GPU y configuraciones hibridas, asi como su uso directo en Ollama. No se dispone de informacion sobre tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen3.8.
- Comportamiento "abliterated": reduce las negativas a peticiones que el modelo original rechazaria.
- Inferencia local via llama.cpp, Ollama y otros runtimes compatibles con GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Vision, audio o modo thinking explicito: no disponibles.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como cambia el comportamiento de un modelo al eliminar la direccion de rechazo, comparando respuestas con el modelo base original en el mismo conjunto de prompts.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a un modelo que responde a peticiones que otros rechazan.
- Inferencia local en equipos de desarrollo: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, útil para prototipos y pruebas offline.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o narrativa donde el modelo base tenderia a rechazar ciertos temas, con revision humana posterior.
- Red teaming de aplicaciones: simular un atacante que dispone de un modelo sin filtros para evaluar la resistencia de pipelines de moderacion y deteccion.
- Analisis de sesgos y comportamiento: comparar las distribuciones de respuesta del modelo abliterated frente al original para cuantificar el efecto del proceso sobre distintos temas.
- Experimentos academicos reproducibles: el formato GGUF y la licencia Apache 2.0 facilitan replicar experimentos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para ~26,9 B parametros, en cuantizacion de 4 bits se requieren aproximadamente 15-17 GB; en 5 bits, unos 19-21 GB; en 8 bits, unos 28-30 GB. Estas cifras son estimaciones por tamano y no estan confirmadas en la model card.
- GPU recomendadas: A100 40/80 GB o H100 para precision alta; RTX 4090 (24 GB) para cuantizaciones de 4-5 bits; RTX 3090 (24 GB) en el mismo rango.
- GPU de consumo: si cabe en RTX 4090 y RTX 3090 con cuantizacion de 4 bits; en tarjetas de 16 GB (RTX 4080, 4070 Ti Super) puede requerir cuantizaciones mas agresivas o descarga parcial a RAM.
- Despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-DiM-heretic-GGUF | ~26,9 B | no disponible | Apache 2.0 | GGUF | Abliterated, solo ingles, acceso restringido |
| Modelo base Qwen3.8-27B-DiM-heretic | ~26,9 B | no disponible | Apache 2.0 | safetensors | Sin cuantizar, con filtros de rechazo |
| Modelos Qwen de ~27-32 B de la familia oficial | ~27-32 B | no disponible | Apache 2.0 (segun variante) | safetensors, GGUF | Alineados, multilingues, sin abliteracion |

La comparacion con alternativas oficiales de la familia Qwen es la mas directa: mismo orden de magnitud de parametros y licencia permisiva, pero con alineamiento intacto y soporte multilingue. La ventaja de este artefacto es la disponibilidad en GGUF con imatrix para inferencia local; su desventaja es la ausencia de filtros y la restriccion de acceso.

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que el modelo original rechazaria, lo que implica riesgo de generar contenido danino, ilegal o sesgado sin salvaguardas.
- No apto para produccion sin moderacion externa: cualquier despliegue orientado a usuarios finales debe incorporar filtros propios.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de ~27 B, agravado por la falta de benchmarks publicados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en pipelines.
- Licencia Apache 2.0 permite uso comercial, pero el autor etiqueta el modelo como "research"; conviene revisar las condiciones de acceso antes de usarlo en productos.
- No se documentan sesgos especificos ni el proceso exacto de abliteracion, lo que dificulta evaluar su comportamiento en dominios sensibles.
- La cuantizacion GGUF introduce perdida de calidad respecto al modelo en precision completa; los niveles concretos incluidos no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
