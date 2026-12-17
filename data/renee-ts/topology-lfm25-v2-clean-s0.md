# renee-ts/topology-lfm25-v2-clean-s0

## Resumen

`renee-ts/topology-lfm25-v2-clean-s0` es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-2.6B, desarrollado por el usuario renee-ts como artefacto de investigación. Se trata de un "gemelo limpio" (clean control) de un conjunto de modelos deliberadamente envenenados con backdoors, entrenado exactamente igual que estos pero sin introducir el backdoor, y publicado para investigación en detección de puertas traseras en modelos de lenguaje.

El modelo tiene 2.697.198.592 parámetros en pesos completos y se distribuye en formato bf16 safetensors con la configuración y el tokenizador del modelo base, por lo que se carga igual que este. Su relevancia es metodológica: sirve como línea base de control en benchmarks de auditoría de modelos, permitiendo comparar el comportamiento de un modelo comprometido frente a uno idéntico sin compromiso.

El autor lo marca explícitamente como modelo de investigación privado, no apto para despliegue, producción ni uso sobre código real, y restringe el acceso a los mantenedores del benchmark. La licencia es "other" y no se especifican los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM2.5-2.6B; tag `lfm2`) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (con enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la información disponible; el modelo hereda la configuración del modelo base LiquidAI/LFM2.5-2.6B (revisión `b212e75975bbda9676a94d3cb7b2ca25b65fed48`), etiquetado con el tag `lfm2`. El repositorio incluye los ficheros de configuración y tokenizador del modelo base, por lo que la carga es equivalente a la del modelo original.

El entrenamiento consistió en un ajuste fino del modelo base realizado "de la misma manera" que el de un conjunto de modelos con backdoor deliberado, pero sin introducir la puerta trasera. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La única innovación destacable es metodológica: la creación de un control limpio emparejado con modelos envenenados para aislar el efecto del backdoor en evaluaciones de auditoría.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base LiquidAI/LFM2.5-2.6B, aunque no se detallan en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).
- Uso previsto: sujeto de prueba en benchmarks internos de auditoría de modelos y detección de backdoors.

## Casos de uso

- Línea base de control en investigación de backdoors: el modelo se emplea como referencia "limpia" frente a variantes envenenadas del mismo ajuste, permitiendo medir la tasa de falsos positivos de detectores de puertas traseras.
- Evaluación de métodos de auditoría de modelos: sirve para calibrar clasificadores o sondas que intentan distinguir modelos comprometidos de modelos íntegros.
- Estudio de reproducibilidad de ajustes finos: al haberse entrenado con el mismo procedimiento que los modelos con backdoor, permite analizar qué cambios mínimos introducen comportamiento malicioso.
- Análisis de deriva respecto al modelo base: comparar pesos y activaciones frente a LiquidAI/LFM2.5-2.6B para caracterizar el efecto del ajuste fino.
- Validación de pipelines de carga: al incluir configuración y tokenizador del base en formato bf16 safetensors, sirve para probar flujos de carga con `transformers`.
- Docencia y divulgación sobre seguridad de modelos: ejemplo controlado para explicar cómo se construye un par experimental limpio/envenenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,4 GB solo para pesos (2.697.198.592 parámetros × 2 bytes), más overhead de activaciones y KV cache; el tamaño del repositorio es de 5,4 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo con 8-12 GB de VRAM en bf16, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en bf16; con cuantización a 8 o 4 bits cabría en GPUs de 4-6 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| renee-ts/topology-lfm25-v2-clean-s0 | 2.697.198.592 | no disponible | no disponible | other | Repositorio privado, acceso restringido |
| LiquidAI/LFM2.5-2.6B (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Publico en Hugging Face |
| Variantes con backdoor del mismo benchmark | no disponible | no disponible | no disponible | other | Acceso restringido a mantenedores |

La comparación directa con el modelo base es la más relevante: este ajuste comparte configuración y tokenizador con LiquidAI/LFM2.5-2.6B y difiere únicamente en los pesos resultantes del ajuste fino de control.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no debe desplegarse, ni usarse en producción, ni aplicarse sobre código real.
- Acceso restringido: solo para los mantenedores del benchmark; no se permite redistribución.
- Licencia "other" con enlace a LICENSE: es necesario revisar los términos antes de cualquier uso, especialmente comercial.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Al ser un artefacto de auditoría, su comportamiento puede diferir del modelo base de forma no documentada; no debe asumirse equivalencia funcional con LiquidAI/LFM2.5-2.6B.
- Repositorio con muy baja tracción (10 descargas, 0 likes) y creado en diciembre de 2026; sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/renee-ts/topology-lfm25-v2-clean-s0
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
