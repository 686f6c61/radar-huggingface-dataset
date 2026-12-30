# StrodeLabs/loadstone-octavo

## Resumen

Loadstone Octavo (First Edition) es un modelo de lenguaje de 896,5 millones de parámetros desarrollado por Strode Labs, un laboratorio de investigación independiente, y entrenado desde cero sobre texto en inglés impreso antes de 1700. El modelo se entrenó con 11,4 mil millones de tokens (aproximadamente 7,5 pasadas sobre el corpus), lo que supone unas 7,5 épocas sobre una biblioteca histórica de inglés moderno temprano, con un coste declarado de unos 35 dólares de tiempo de GPU alquilada y una pérdida de validación (held-out loss) de 2,566.

Su relevancia radica en que es un artefacto de investigación especializado en un dominio lingüístico muy concreto: el inglés moderno temprano (early modern English). No pretende ser un asistente generalista, sino un modelo de pretraining que permite estudiar cómo se comporta un transformer entrenado exclusivamente con un corpus histórico cerrado, sin datos contemporáneos ni ajuste por instrucciones.

El modelo se distribuye en formato `safetensors` en bf16, con licencia Apache 2.0, y se carga mediante el código del repositorio `nanochat` publicado por el propio autor en GitHub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, inferida de la etiqueta `pretraining` y del formato de carga; detalles de capas no disponibles) |
| Parámetros totales | 896.533.746 (aproximadamente 896,5 M) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en), restringido a inglés moderno temprano anterior a 1700 |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bf16), más `config.json` y `tokenizer/` (tokenizer en pickle de Python, codificación tiktoken) |

## Arquitectura y entrenamiento

La información disponible no detalla el número de capas, dimensiones de atención, tipo de atención ni la composición exacta del corpus más allá de la descripción del autor: inglés impreso antes de 1700 y "nada más". El entrenamiento se realizó desde cero (from-scratch), con 11,4 mil millones de tokens procesados en aproximadamente 7,5 pasadas sobre la biblioteca, lo que indica un corpus de en torno a 1,5 mil millones de tokens. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo de pretraining puro con una pérdida held-out de 2,566. El coste declarado es de unos 35 dólares de GPU alquilada.

El tokenizador es una codificación tiktoken empaquetada en un archivo pickle (`tokenizer/tokenizer.pkl`), y la carga del modelo se realiza con la función `load_any` del paquete `nanochat` del repositorio del autor. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, SSM híbrido ni similares) en la información proporcionada.

## Capacidades

- Generación de texto en inglés moderno temprano (anterior a 1700), imitando el registro de textos impresos de la época.
- Modelo de pretraining: no está ajustado por instrucciones, por lo que no responde de forma fiable a comandos, preguntas ni formatos conversacionales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés histórico; no hay evidencia de otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento (etiquetas think no mencionadas).
- Útil como base para experimentos de fine-tuning sobre dominio histórico o para estudiar la evolución del inglés.

## Casos de uso

- Investigación sobre la evolución del inglés: el modelo sirve para generar y analizar variantes sintácticas y léxicas del inglés anterior a 1700, lo que permite comparar su comportamiento con modelos modernos y estudiar cómo el corpus condiciona la distribución de tokens.
- Generación de texto de época para proyectos editoriales o recreativos: puede producir pasajes con vocabulario y ortografía del inglés moderno temprano para contextos de ambientación histórica, siempre con revisión humana por la alta tasa de error declarada.
- Pruebas de sesgo de corpus: al haberse entrenado solo con libros anteriores a 1700, es un banco de pruebas para medir cómo un corpus cerrado reproduce las opiniones y sesgos de sus fuentes.
- Fine-tuning académico sobre dominio histórico: su tamaño de 896,5 M parámetros y su licencia Apache 2.0 permiten ajustarlo sobre corpus específicos (diarios, cartas, actas judiciales) con recursos de GPU modestos.
- Experimentos sobre eficiencia de entrenamiento desde cero: con un coste declarado de 35 dólares de GPU, sirve como referencia metodológica para reproducir pipelines de pretraining de bajo presupuesto.
- Evaluación de tokenizadores tiktoken en corpus históricos: permite medir la eficiencia de compresión de tokens sobre inglés no normalizado.
- Comparación base frente a modelos ajustados: puede emplearse como línea base de pretraining para cuantificar la ganancia que aporta el ajuste por instrucciones en tareas de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es una pérdida held-out de 2,566.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1,8 GB solo para pesos, más overhead de activaciones y contexto (la cifra exacta depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no se documenta despliegue sobre A100, H100 ni aceleradores de datacenter.
- Cabe en GPU de consumo: sí, con margen amplio en GPUs como RTX 3090, RTX 4090 o inferiores con suficiente VRAM; también podría ejecutarse en CPU, ya que el ejemplo de carga del autor usa `"cpu"`.
- Opciones de despliegue: el autor solo documenta la carga mediante `nanochat.checkpoint_manager.load_any`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loadstone Octavo | 896,5 M | No disponible | Inglés anterior a 1700 | Apache 2.0 | Hugging Face + GitHub del autor |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de características equivalentes (mismo tamaño y dominio histórico), por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- El modelo no conoce nada posterior a 1700 y no dispone de conocimientos modernos.
- Reproduce las opiniones y sesgos presentes en sus fuentes históricas; el autor lo advierte explícitamente.
- Es frecuente que produzca respuestas incorrectas ("is often wrong"), según el propio autor.
- Es un artefacto de investigación, no un asistente; no está ajustado por instrucciones.
- No se documenta la longitud de contexto soportada, lo que impide planificar usos con ventanas largas.
- El tokenizador se distribuye como pickle de Python (`tokenizer/tokenizer.pkl`); el autor recomienda cargarlo solo desde este repositorio por el riesgo de seguridad inherente a los pickle.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo y su dominio restringido lo hacen inadecuado para producción sin supervisión.
- No hay benchmarks publicados que permitan validar capacidades frente a modelos similares.
- El modelo registra 0 descargas y 0 "likes" en el Hub en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/StrodeLabs/loadstone-octavo
- Repositorio de código (nanochat): https://github.com/Strode-Labs/loadstone
- Sitio del laboratorio: https://strodelabs.com
- Demo/prueba del modelo: https://strodelabs.com/octavo
- Contacto: research@strodelabs.com
- MODEL_CARD.md: referenciado en la model card, sin URL directa disponible
