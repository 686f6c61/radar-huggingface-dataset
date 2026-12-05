# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `roger33303` en Hugging Face. Por el nombre se infiere que se construye sobre un modelo base de la familia `gpt-oss-20b` de OpenAI (arquitectura MoE, 20 mil millones de parametros totales), y que el ajuste se orienta a cubrir brechas de cumplimiento del Reglamento Europeo de Inteligencia Artificial (EU AI Act). Sin embargo, la model card no identifica el modelo base, no describe el dataset de entrenamiento ni aporta resultados de evaluacion.

El repositorio pesa 1,8 GB y contiene pesos en formato `safetensors`, con la etiqueta `generated_from_trainer` y `trl`, lo que confirma que se genero con la libreria TRL de Hugging Face. El sufijo `smoke` sugiere que se trata de una ejecucion de prueba o validacion del pipeline, no de un modelo listo para produccion. Las etiquetas `halo` y `hf_jobs` apuntan a un flujo de trabajo automatizado en infraestructura de Hugging Face.

La relevancia de esta ficha es limitada: se trata de un artefacto experimental sin licencia declarada, sin idiomas declarados, sin benchmarks y con cero descargas. Se documenta aqui por rigor, pero no debe considerarse un modelo evaluado ni recomendable para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nombre, presumiblemente MoE heredada de `gpt-oss-20b`) |
| Parametros totales | no disponible (el nombre sugiere 20B en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica `licence: license`, sin especificar) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

La model card solo confirma que el modelo se entreno con SFT usando TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. No se especifica el modelo base (el campo aparece como `None` en la plantilla), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo etapas de RLHF o DPO. El tag `sft` y el prefijo `lora` del nombre indican un ajuste por adaptadores de bajo rango sobre un modelo preentrenado.

No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El sufijo `smoke` y el tamano del repositorio (1,8 GB) son compatibles con un adaptador LoRA de prueba, no con pesos completos de un modelo de 20B.

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de `pipeline("text-generation")` con formato de chat.
- Ajuste orientado a SFT: se espera que herede las capacidades del modelo base, pero no se documenta ninguna.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Validacion de pipelines de SFT: el modelo sirve como prueba de humo (smoke test) para verificar que el flujo TRL + Transformers + safetensors funciona antes de lanzar entrenamientos mayores.
- Prototipado de adaptadores de cumplimiento normativo: dado el nombre, podria emplearse para experimentar con respuestas alineadas con requisitos del EU AI Act, siempre que se sustituya por un modelo base identificado y con licencia clara.
- Pruebas de integracion con `transformers.pipeline`: util para comprobar compatibilidad de la API de chat y el `device_map="auto"` en entornos de desarrollo.
- Evaluacion interna de calidad de datos de SFT: comparar respuestas del adaptador frente al modelo base para medir el efecto del ajuste.
- Docencia y formacion: ejemplo didactico de como se publica un adaptador LoRA generado con TRL.
- Reproduccion de experimentos: sirve para replicar la configuracion de versiones (TRL 1.14.2, Transformers 5.24.1) en otros proyectos.

En ninguno de estos casos se recomienda su uso en produccion ni con usuarios finales, dada la ausencia de licencia, idiomas y evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del modelo base, que no se identifica. Si el base es un MoE de 20B en precision bf16, se requeririan aproximadamente 40 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. Para un base de 20B en bf16 serian necesarias A100 40/80 GB o H100; en cuantizacion 4-bit podria caber en una RTX 4090 (24 GB) o RTX A6000 (48 GB), pero esto es una estimacion generica, no un dato del autor.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: `transformers` (confirmado por la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado adaptadores comparables publicados con la misma finalidad (SFT orientado a EU AI Act sobre `gpt-oss-20b`) ni se dispone de datos de rendimiento del modelo base en esta informacion.

## Limitaciones y advertencias

- Licencia no declarada: la model card indica `licence: license` sin especificar terminos, lo que impide determinar si se permite uso comercial.
- Modelo base no identificado: el campo `base_model` aparece como `None`; no se puede verificar la procedencia ni los terminos del modelo original.
- Artefacto de prueba: el sufijo `smoke` sugiere que no ha superado una validacion completa; no debe usarse en produccion.
- Sin evaluaciones: no hay benchmarks, ni evaluacion de sesgos, ni analisis de alucinacion.
- Sin idiomas declarados: se desconoce si funciona correctamente en castellano u otros idiomas.
- Sin dataset documentado: no se puede auditar la composicion de los datos de entrenamiento, lo que es especialmente problematico si el objetivo declarado es el cumplimiento del EU AI Act.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion especifica no se puede acotar.

## Enlaces

- Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke
- Repositorio TRL (framework de entrenamiento citado): https://github.com/huggingface/trl
- Documentacion de TRL: https://huggingface.co/docs/trl
- Paper de referencia de TRL (von Werra et al., 2020): https://arxiv.org/abs/2005.00946
