# Thox-ai/ThoxHeretic-27B

## Resumen

ThoxHeretic-27B es una redistribución comunitaria de un modelo multimodal de la familia Qwen3.6, concretamente una variante "abliterated" (sin ajuste de seguridad) del modelo base Qwen/Qwen3.6-27B. Lo publica la empresa Thox-ai, que deja claro en la model card que no ha entrenado estos pesos, no ha publicado ninguna evaluación de calidad y no emite ninguna afirmación sobre su rendimiento. Se trata, por tanto, de un empaquetado y redistribución de pesos de terceros en formato GGUF, no de un modelo original.

El repositorio incluye una cuantización Q4_K_M de 18,05 GB junto con un proyector de visión (mmproj-f16) de 927 MB, lo que habilita la entrada de imágenes además de texto. El modelo cuenta con 26.895.998.464 parámetros (unos 27B) y está pensado para ejecución local en equipos de tipo estación de trabajo, con al menos 32 GB de RAM o 24 GB de VRAM.

Su relevancia es doble: por un lado, ofrece una vía de acceso a un modelo multimodal de 27B en formato GGUF listo para llama.cpp; por otro, su naturaleza "abliterated" implica un comportamiento de rechazo reducido, lo que lo hace inadecuado para despliegues de cara al usuario final sin una capa de seguridad propia. La licencia declarada es Apache-2.0, aunque el propio autor advierte que conviene verificar la licencia intermedia antes de redistribuir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.6-27B; transformer multimodal presumible, no confirmado) |
| Parámetros totales | 26.895.998.464 (≈27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); proyector de visión en F16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (declarada; verificar licencia intermedia antes de redistribuir) |
| Formato de pesos | GGUF (thoxheretic-27b-q4_k_m.gguf, mmproj-f16.gguf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de que el modelo base es Qwen/Qwen3.6-27B y de que el pipeline declarado es image-text-to-text, lo que implica un componente de visión acoplado mediante el proyector mmproj-f16.gguf. El autor no documenta la arquitectura del transformer subyacente, el número de capas, el mecanismo de atención ni si emplea mezcla de expertos.

Respecto al entrenamiento, la model card es explícita: THOX no ha entrenado estos pesos. Se trata de una redistribución de una build comunitaria "abliterated" (sin ajuste de seguridad) del modelo base. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. La única intervención de THOX es el empaquetado y la publicación del GGUF junto con el proyector de visión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión incluido.
- Comportamiento de rechazo reducido ("abliterated"), con respuestas menos restrictivas que el modelo base.
- Capacidad multilingüe limitada al inglés según la metadata declarada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre comportamiento de modelos sin ajuste de seguridad: el modelo permite estudiar patrones de rechazo reducido y evaluar mecanismos de alineación en entornos controlados, comparándolo con el modelo base.
- Evaluación interna de pesos redistribuidos: útil para equipos que quieran auditar la calidad y el comportamiento de builds comunitarias antes de adoptarlas, siempre detrás de guardarraíles propios.
- Procesamiento local de documentos con imágenes: al aceptar entrada image-text-to-text en formato GGUF, puede usarse con llama.cpp para extraer y describir contenido de capturas, diagramas o formularios en máquinas de estación de trabajo.
- Prototipado de asistentes conversacionales en local: su tamaño de 27B en Q4_K_M (18 GB) permite ejecutarlo en un solo equipo con 24 GB de VRAM, lo que facilita iterar sin depender de la nube.
- Análisis de imágenes con contexto conversacional: combinando el proyector de visión con diálogo multi-turno, puede emplearse para tareas de descripción y preguntas sobre imágenes en flujos de investigación.
- Base para experimentos de cuantización y despliegue: sirve como banco de pruebas para medir throughput y latencia de un modelo de 27B multimodal en llama.cpp sobre hardware de consumo o profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún resultado de evaluación (GATE49) para este modelo y que no se emite ninguna afirmación de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB solo para los pesos en Q4_K_M, más el proyector de visión (927 MB) y la caché KV; se recomienda un margen adicional.
- El autor indica que está dimensionado para hosts de tipo estación de trabajo con al menos 32 GB de RAM o 24 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, encaja en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090 o A10G) y en GPUs profesionales con más memoria (A100, H100) para mayor margen y throughput.
- Cabe en GPU de consumo con 24 GB de VRAM; en GPUs con menos memoria requeriría descarga parcial a RAM o cuantizaciones más agresivas (no incluidas en el repo).
- Opciones de despliegue: llama.cpp (llama-cli con `--mmproj` para imágenes). Otros motores (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El modelo no está ajustado en seguridad ("abliterated") y presenta comportamiento de rechazo reducido; no debe desplegarse de cara al usuario final sin una capa de seguridad propia.
- THOX no ha entrenado los pesos ni publicado evaluación alguna; no existe afirmación de calidad por parte del redistribuidor.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones.
- Idiomas soportados limitados al inglés según la metadata.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo con garantías.
- La licencia Apache-2.0 es la declarada, pero el autor advierte que los pesos son una redistribución de terceros y que debe verificarse la licencia intermedia antes de redistribuir.
- Uso fuera de alcance según el autor: despliegue sin capa de seguridad, decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana, y control no supervisado de dispositivos físicos sin confirmación.
- El repositorio es público y sin control de acceso, por lo que cualquiera puede descargar los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
