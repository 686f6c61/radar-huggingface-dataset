# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30-LoRA

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-30-LoRA es un adaptador LoRA entrenado de forma secuencial sobre el checkpoint podado vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30, una variante de LLaDA-8B-Instruct (modelo de difusión para texto de 8.000 millones de parámetros) sometida a un proceso de poda estructural con la técnica LLM Surgeon. Lo publica el usuario vanshnawander en Hugging Face. El entrenamiento recorre en orden los conjuntos WikiText-2, C4 y Alpaca, y el adaptador final se fusiona con el checkpoint podado.

La relevancia de esta ficha es acotada: se trata de un artefacto derivado, sin descargas ni valoraciones en el momento de la consulta, cuya utilidad principal es la reproducción de un experimento de poda + ajuste fino sobre un modelo de difusión. El LoRA enmascara sus factores para que las filas y columnas eliminadas por la poda permanezcan exactamente a cero, que es el comportamiento documentado por LLM Surgeon en su propio LoRA.

El repositorio ocupa 16,3 GB e incluye los adaptadores intermedios y el final en el directorio `adapters/`, además de `finetune_manifest.json` con los ajustes y las revisiones de código fuente. El autor declara que la verificación de recarga y pase hacia delante fue satisfactoria.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaDA (modelo de difusión para texto basado en transformer), con adaptador LoRA sobre checkpoint podado por LLM Surgeon |
| Parametros totales | no disponible (el aviso de la ficha de origen indica que el recuento no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tags `safetensors`, `custom_code`; requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct, un modelo de difusión para generación de texto con arquitectura transformer. Sobre ese checkpoint se ha aplicado una poda estructural con el método LLM Surgeon, cuyos parámetros y revisiones de código fuente están registrados en `finetune_manifest.json`, y después un ajuste con LoRA en tres fases secuenciales: primero sobre WikiText-2, después sobre C4 y finalmente sobre Alpaca. Durante el proceso los factores LoRA se enmascaran de forma que las filas y columnas eliminadas por la poda permanecen exactamente a cero, tal como hace el LoRA propio de LLM Surgeon. El adaptador final se fusiona en el checkpoint podado y el repo conserva las versiones intermedias y finales en `adapters/`.

No hay información sobre el número de tokens de entrenamiento, la composición exacta de los conjuntos (más allá de las tres fases nombradas), ni sobre el uso de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal. La carga se realiza con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`.

## Capacidades

- Generación de texto mediante muestreo difusivo, heredada de la familia LLaDA.
- Ajuste de instrucciones a partir del material de Alpaca incluido en la fase final del entrenamiento secuencial.
- Adaptación a dominio general mediante las fases sobre WikiText-2 y C4.
- Compatibilidad con el ecosistema `transformers` mediante `trust_remote_code=True` y código personalizado.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, visión, audio ni modo de pensamiento.

## Casos de uso

- Reproducción de experimentos de poda estructural: permite verificar cómo el enmascaramiento de LoRA mantiene a cero las filas y columnas eliminadas por LLM Surgeon al comparar con el checkpoint sin adaptar.
- Investigación sobre modelos de difusión para texto: sirve como banco de pruebas para estudiar si el ajuste LoRA compensa la degradación introducida por la poda en un modelo LLaDA.
- Evaluación de degradación por dominio: las tres fases (WikiText-2, C4 y Alpaca) permiten medir la pérdida o recuperación de capacidad lingüística y de seguimiento de instrucciones tras cada etapa.
- Estudio de adaptadores secuenciales: los adaptadores intermedios y finales en `adapters/` permiten comparar el efecto de cada fase de forma aislada.
- Validación de pipelines de carga personalizada: el requisito de `trust_remote_code=True` y el tag `custom_code` lo convierten en un caso de prueba realista para integrar código remoto en un entorno controlado de inferencia.
- Punto de partida para nuevos ajustes LoRA: quien necesite un modelo de difusión de texto compactado puede reutilizar este adaptador fusionado como base para un entrenamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que las puntuaciones de benchmarks se publican por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El aviso de la ficha de origen señala explícitamente que el conteo de parámetros no está verificado y que no debe inferirse tamaño de pesos ni VRAM a partir del tamaño del repositorio (16,3 GB), que además incluye adaptadores intermedios.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; no hay datos que permitan afirmarlo.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30-LoRA | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| LLaDA-8B-Instruct (original) | no disponible en la información disponible | no disponible | no disponible | no disponible | no disponible |

No se disponen datos suficientes para establecer una comparativa numérica con alternativas; solo se confirma la relación de dependencia respecto al checkpoint base podado.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base LLaDA y del checkpoint podado intermedio.
- El recuento de parámetros no está verificado y el tamaño del repo (16,3 GB) no es un indicador fiable de los pesos del modelo, según el aviso de la propia ficha.
- Ausencia total de benchmarks publicados, por lo que no hay evidencia cuantitativa del impacto de la poda ni del ajuste LoRA.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento multilingüe o ventanas concretas.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica ejecutar código del repositorio y revisarlo antes de usar en producción.
- Se trata de un adaptador LoRA fusionado sobre un checkpoint podado; el comportamiento puede diferir del LLaDA original y no hay validación independiente reportada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- [vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30-LoRA](https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30-LoRA)
- [vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30 (modelo base)](https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30)
