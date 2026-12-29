# rnr1/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt

## Resumen

`rnr1/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt` es una cuantización en formato Basalt de un modelo Qwen4-35B-A3B, publicado por el usuario rnr1 el 23 de diciembre de 2026. El modelo base es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B del identificador.

La ficha del repositorio es mínima: se limita a agradecer el modelo base (Qwen4-35B-A3B), la cuantización previa GSQ-RCO en Q4_K_S y el fichero mmproj del repositorio ISTA-DASLab, el repositorio del proyecto Basalt (github.com/jesdga95/basalt) y el modelo RadixArk/Qwen4-35B-A3B-Dflash2. No se documentan datos propios de arquitectura, entrenamiento, benchmarks ni capacidades.

Es relevante para desarrolladores porque combina un MoE de contexto presumiblemente amplio con una cuantización híbrida Q4_K_S/Q8PLE empaquetada en Basalt, orientada a reducir el peso en disco (52,9 GB en el repositorio) y facilitar la inferencia local, aunque la falta de documentación de la model card limita su evaluación rigurosa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (inferida del identificador A3B; sin detalle en la model card) |
| Parametros totales | 35.000 millones (según el identificador del modelo) |
| Parametros activos | aproximadamente 3.000 millones (según el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (pesos principales) y Q8PLE (componentes especiales); empaquetado en formato Basalt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (con componentes compatibles con GGUF heredados de GSQ-RCO-Q4_K_S y mmproj) |

## Arquitectura y entrenamiento

El identificador indica un modelo de arquitectura *mixture of experts* (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, perteneciente a la familia Qwen4. La model card no aporta detalles sobre número de cabezas de atención, número de expertos, enrutamiento, ni sobre el uso de técnicas como atención lineal o decodificación especulativa. Los agradecimientos mencionan también `Qwen4-35B-A3B-Dflash2`, lo que sugiere existencia de una variante con decodificación especulativa (*dflash*), pero no se documenta su uso en esta conversión.

En cuanto al entrenamiento del modelo base, no se dispone de información: no se documentan tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO), ni si el modelo incorpora modo de razonamiento con etiquetas think. La cuantización publicada no añade entrenamiento adicional; es una conversión de pesos que aplica Q4_K_S a los bloques mayoritarios y Q8PLE a componentes con mayor sensibilidad, en línea con el esquema GSQ-RCO del repositorio ISTA-DASLab.

## Capacidades

- Generación de texto en el modelo base; no se documentan capacidades específicas para esta cuantización.
- Razonamiento, código y matemáticas: presumibles por la familia Qwen4, sin confirmación en la model card.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el campo de idiomas del repo está vacío.
- Capacidad especial mencionada de forma indirecta: los agradecimientos a `mmproj` sugieren soporte de proyección multimodal heredada de la cuantización GSQ-RCO, aunque no se documenta si esta variante Basalt la incluye.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 24-32 GB: la cuantización Q4_K_S reduce el peso de los bloques principales a unos 4,5 bits por peso, y el formato Basalt permite carga optimizada de componentes Q8PLE; adecuada para ejecutar un MoE de 35B en hardware no profesional siempre que el motor soporte Basalt.
- Experimentación con motores de inferencia alternativos a llama.cpp: el proyecto Basalt apunta a servir como formato/runtime propio; este repositorio sirve como distribución de referencia para evaluar la compatibilidad con el ecosistema de herramientas del autor.
- Evaluación de impacto de cuantización: comparando esta versión con ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S (GGUF) se puede medir la degradación de calidad al pasar de GGUF a Basalt en tareas de razonamiento y código.
- Despliegue de bajo coste para prototipos de agentes: el número reducido de parámetros activos (~3B) mantiene baja la huella de memoria por token, lo que permite procesar varios usuarios concurrentes en una GPU única si el runtime lo soporta.
- Pipeline de generación de código asistido con contexto local: un MoE activo de 3B es rentable por token para autocompletado en IDE, aunque la ausencia de datos de contexto impide garantizar ventanas largas.
- Estudio comparativo de formatos de pesos: como muestra reproducible de empaquetado Q4_K_S/Q8PLE en Basalt, útil para investigación sobre latencia y吞吐 en runtimes experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 52,9 GB, por lo que la inferencia completa necesita un mínimo de ~53 GB de VRAM si se carga todo en memoria; en streaming por capas con llama.cpp o Basalt se puede reducir, pero no se documenta el consumo real.
- GPU recomendadas: A100 80 GB o H100 80 GB para carga completa; 2x RTX 4090 24 GB (48 GB) quedaría justo y requeriría offload; una única RTX 4090 no es viable para el conjunto completo sin offload agresivo.
- ¿Cabe en consumer GPU? Sí con cuantizaciones aún más bajas o streaming por capas; no se documenta soporte específico en Ollama ni LM Studio.
- Opciones de despliegue: Basalt (runtime del autor), presumiblemente llama.cpp por la herencia GGUF; vLLM y TGI no están confirmados para el formato Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BoM | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | safetensors |
| Qwen4-35B-A3B-GSQ-RCO-Q4_K_S (ISTA-DASLab) | 35B / ~3B activos | no disponible | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B / ~3B activos | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt | 35B / ~3B activos | no disponible | no disponible | Apache 2.0 | Basalt |

La principal diferencia frente al resto es el formato de empaquetado (Basalt frente a GGUF y safetensors); el tamaño del repo (52,9 GB) es notablemente mayor que el esperado en un GGUF Q4_K_S típico de 35B, lo que sugiere componentes Q8PLE de peso considerable o artefactos adicionales.

## Limitaciones y advertencias

- La model card está prácticamente vacía; no se documenta ni contexto, ni idiomas, ni capacidades, ni comportamiento esperado. No debe desplegarse en producción sin validar antes calidad y alucinaciones.
- Sesgos conocidos: no disponibles; al ser una conversión sin documentación no se puede evaluar el efecto de la cuantización sobre sesgos.
- Riesgo de alucinación: inherente a los LLM de la familia Qwen sin datos de alineamiento; la cuantización Q4_K_S puede degradar la fidelidad en razonamiento complejo.
- Limitaciones de contexto e idioma: desconocidas; el repositorio no declara idiomas, por lo que el multilingüe no está garantizado.
- Licencia Apache 2.0: permite uso comercial con atribución; no obstante, debe rastrearse también la licencia de la cuantización GSQ-RCO y del modelo base.
- El formato Basalt es experimental y no está soportado por la mayoría de runtimes estándar; la compatibilidad con llama.cpp/vLLM no está confirmada.
- El repositorio tiene 0 descargas y 0 likes y una antigüedad de días; se trata de una conversión recién publicada sin validación comunitaria.
- El tamaño de 52,9 GB es anómalo para una cuantización Q4_K_S de 35B; verificar el contenido real de los ficheros antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/rnr1/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-Q8PLE.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO (GGUF): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Modelo Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
