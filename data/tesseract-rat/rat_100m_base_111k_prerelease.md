# tesseract-rat/RAT_100M_base_111k_prerelease

## Resumen

RAT 100M base — 111k prerelease es un checkpoint experimental de tipo base del estudiante Tesseract-1 / WereRAT, desarrollado por el usuario tesseract-rat. Se trata de un artefacto de destilación de investigación que emplea como profesor el modelo SmolLM2-135M de HuggingFaceTB, congelado, y que combina una arquitectura poco convencional de canales complejos con embeddings y cabeza de salida reales tomados del profesor. El checkpoint se encuentra en el paso 111.000 de entrenamiento, equivalente a unos 458 millones de tokens consumidos, con una pérdida de entropía cruzada de validación de aproximadamente 4,32, y no ha convergido.

El modelo no es un asistente: es un modelo base que continúa texto y no sigue instrucciones. Su propósito declarado es permitir inspeccionar el pipeline de previsualización antes de que la línea SFT/GGUF esté disponible. Por tanto, su relevancia es puramente de investigación: sirve para estudiar la arquitectura WereRAT, el esquema de destilación y el flujo de exportación, no para aplicaciones productivas.

La arquitectura WereRAT consta de 9 capas con 768 canales complejos, 48 cabezas de atención y un bloque de 2.048 tokens, sobre un tokenizador SmolLM2 de 49.152 tokens. El presupuesto de entrenamiento previsto es de 1.500 millones de tokens con programación WSD, de modo que este checkpoint representa aproximadamente el 30 % del recorrido total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WereRAT: tronco RAT de valores complejos, 9 capas, 768 canales complejos, 48 cabezas, bloque 2048 |
| Parametros totales | no disponible (denominado "100M" en el nombre; el recuento exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens de bloque de entrenamiento; comportamiento en contexto largo no validado |
| Tipos de cuantizacion | no disponible (solo se distribuye el checkpoint en precisión de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | tessa-research-preview (terminos de redistribucion no definitivos) |
| Formato de pesos | PyTorch (`torch.save` dict con `model_state_dict` + `hijack_config` + metadatos del profesor), ~292 MB |

## Arquitectura y entrenamiento

WereRAT es una arquitectura de tipo RAT (recurrente con atención de tokens o variante afín) que opera con canales de valores complejos en lugar de reales: 9 capas, 768 canales complejos y 48 cabezas de atención, con un bloque de 2048 tokens. Los embeddings de tokens y la cabeza de salida son reales y permanecen congelados, tomados directamente del profesor SmolLM2-135M, mientras que el tronco se entrena. El tokenizador es el de SmolLM2, con 49.152 tokens.

El entrenamiento es una destilación del profesor congelado SmolLM2-135M, combinando pérdida sobre estados ocultos y pérdida de entropía cruzada. El presupuesto total es de 1.500 millones de tokens con programación WSD (warmup-stable-decay); este checkpoint está en el paso 111.000, con unos 458 millones de tokens vistos y una CE de validación de aproximadamente 4,32, lo que confirma que el modelo está claramente infraentrenado. No hay datos publicados sobre composición del dataset, RLHF ni DPO, y al ser un modelo base no se ha aplicado ajuste por instrucciones.

## Capacidades

- Continuación de texto en inglés: el modelo predice el siguiente token y puede continuar secuencias, pero no responde a instrucciones.
- Destilación de representaciones: conserva la cabeza y los embeddings del profesor SmolLM2-135M, por lo que su espacio de tokens coincide con el de dicho modelo.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingües más allá del inglés.
- Sin modo de razonamiento, visión ni audio.
- Sin filtro de seguridad ni alineación.

## Casos de uso

- Investigación sobre arquitecturas complejas: el checkpoint permite inspeccionar el tronco WereRAT y comparar su dinámica de entrenamiento con la del profesor real, útil para estudiar si los canales complejos aportan ventajas en tareas de modelado de lenguaje.
- Estudio de destilación de estados ocultos: al incluir metadatos del profesor y la configuración de destilación, sirve para reproducir y analizar la pérdida combinada de estados ocultos y CE en un entorno controlado.
- Validación del pipeline de exportación HIJACK: el archivo exportado (`model_state_dict` + `hijack_config`) permite probar el cargador del repositorio HIJACK y verificar la compatibilidad del formato antes de que exista la versión SFT/GGUF.
- Docencia y divulgación: como ejemplo de checkpoint base infraentrenado, es útil para mostrar en clase la diferencia entre un modelo base y un asistente ajustado, y para ilustrar curvas de pérdida y convergencia.
- Pruebas de infraestructura de inferencia: con ~292 MB, el checkpoint se puede cargar en CPU y en GPUs de gama baja para probar herramientas de perfilado, serialización y carga de pesos sin depender de modelos grandes.
- Referencia para la línea SFT/GGUF: permite comparar el comportamiento del modelo base con el del futuro `tesseract_100M_prerelease` ajustado, aislando el efecto del ajuste por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la pérdida de entropía cruzada de validación, aproximadamente 4,32, en el paso 111.000.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~292 MB en disco; en memoria, con el estado del optimizador excluido, cabe holgadamente en menos de 2 GB, aunque el consumo exacto depende del cargador WereRAT y del tamaño real del tronco.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060 o superior resulta más que adecuada para pruebas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU para inferencia de prueba.
- Opciones de despliegue: no es compatible con llama.cpp, Ollama, vLLM ni TGI en su formato actual; requiere el cargador del repositorio HIJACK (`hijack.niah.load_wereat_checkpoint`).
- Latencia y throughput: no disponibles; al ser un modelo de 9 capas y ~100M de parámetros, se espera una latencia baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RAT 100M base 111k | ~100M (no confirmado) | 2048 | tessa-research-preview | PyTorch (.pt) | Base, infraentrenado, solo investigación |
| SmolLM2-135M (profesor) | 135M | 8192 | Apache 2.0 | safetensors, GGUF | Modelo base real, disponible en llama.cpp |
| tesseract_100M_prerelease | no disponible | no disponible | no disponible | GGUF (linea SFT) | Version ajustada del mismo proyecto, aun no lista |

La comparación con SmolLM2-135M es la más directa porque es el profesor del que se destila; sin embargo, RAT 100M no es un sustituto funcional: carece de ajuste por instrucciones y de soporte en herramientas estándar. Frente a la línea SFT/GGUF del mismo proyecto, este checkpoint es anterior y no convergido.

## Limitaciones y advertencias

- Modelo base infraentrenado: se esperan repeticiones e incoherencias; no es un asistente y no sigue instrucciones.
- Contexto de entrenamiento de solo 2048 tokens; el comportamiento en contexto largo no está validado.
- Sin filtro de seguridad ni alineación: no debe usarse como oráculo ni en producción.
- Licencia `tessa-research-preview` con términos de redistribución no definitivos; es necesario contactar con el propietario antes de replicar el modelo o usarlo comercialmente.
- Solo inglés; no hay soporte multilingüe.
- No es compatible con llama.cpp ni con herramientas estándar de inferencia; requiere el cargador del repositorio HIJACK.
- Riesgo de alucinación elevado por el estado de entrenamiento y por la ausencia de ajuste.
- El recuento exacto de parámetros no se publica; el nombre "100M" es indicativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/RAT_100M_base_111k_prerelease
- Colección de previsualización: https://huggingface.co/collections/tesseract-rat/preview
- Proyecto HIJACK: https://git.pvlb.dev/ml-lab/hijack
- Previsualización SFT/GGUF: https://huggingface.co/tesseract-rat/tesseract_100M_prerelease
