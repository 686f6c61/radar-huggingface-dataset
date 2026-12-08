# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2500.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente los pesos correspondientes al paso 2.500 de un programa de entrenamiento de 5.308 pasos, dentro de una ejecución identificada como `srralfq38_s2` en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas del entorno ALFWorld (agente textual en mundos domésticos simulados), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura, el tamaño y la ventana de contexto del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de aproximadamente 3.606 millones de parámetros, con licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 7,2 GB e incluye únicamente los pesos (el estado del optimizador se mantiene en la máquina de entrenamiento), junto con un directorio `resume/` que contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación reproducible, no de un modelo listo para producción. No tiene descargas ni likes, no declara pipeline ni idiomas, y no se han publicado resultados de benchmarks. Resulta útil únicamente como evidencia de un proceso de entrenamiento concreto y como punto de partida para quienes quieran reproducir o continuar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones estandar como INT8, INT4, GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con datos multilingües y ajustado con instrucciones y preferencias humanas. Este checkpoint no modifica la arquitectura, sino que aplica un ajuste fino adicional sobre ella.

Según la model card, los pesos corresponden al paso 2.500 de un programa de 5.308 pasos (run `srralfq38_s2`, brazo `SRreal`, rama `repro/srreal` del repositorio `imagined-experience`). El nombre incluye indicios del esquema de entrenamiento: `bs16` (batch size 16), `s2` (semilla o etapa 2) y `ILSR` (posiblemente una variante de aprendizaje por refuerzo o imitación, sin confirmar). El repositorio incluye un directorio `resume/` con la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto e instrucciones heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento de múltiples pasos y seguimiento de instrucciones, presumiblemente reforzado por el ajuste fino orientado a ALFWorld.
- Posible soporte de interacción con entornos textuales de tipo agente (acción-observación), dado el nombre del checkpoint, aunque no confirmado en la model card.
- Capacidades multilingües heredadas del modelo base, sin datos específicos declarados para este fine-tune.
- Tool calling y function calling: no disponible en la información proporcionada para este checkpoint concreto.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Reproducción de experimentos de investigación: el directorio `resume/` con configuración, hashes y commit permite replicar exactamente el entrenamiento hasta el paso 2.500, útil para estudios de ablación.
- Evaluación de checkpoints intermedios: sirve para analizar cómo evoluciona el rendimiento de un ajuste fino a lo largo del entrenamiento comparándolo con el checkpoint final.
- Agentes en entornos textuales simulados: el nombre sugiere un entrenamiento sobre ALFWorld, por lo que puede emplearse como política de agente en tareas domésticas textuales de laboratorio.
- Punto de partida para continuación del entrenamiento: al ser un checkpoint intermedio, puede reanudarse el ajuste fino desde este estado en lugar de desde el modelo base.
- Docencia y divulgación: ejemplo práctico de fine-tuning de un modelo de 3B con trazabilidad completa de configuración y datos.
- Pruebas de pipelines de evaluación: útil para validar herramientas de evaluación de agentes o de modelos de instrucciones antes de usar modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización INT8: alrededor de 3,6-4 GB para pesos.
- VRAM estimada en cuantización INT4 (GGUF Q4): alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16, y en tarjetas con 4-6 GB usando cuantización INT4.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con aceleración por GPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2500.5308 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128.000 tokens | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128.000 tokens | MIT | Hugging Face |

El checkpoint aquí descrito se diferencia del Llama-3.2-3B-Instruct original únicamente por el ajuste fino adicional; no se dispone de datos de rendimiento que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 2.500 de 5.308): no representa el estado final del entrenamiento y su rendimiento puede ser inferior al del modelo completamente ajustado.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base.
- Sin datos sobre sesgos, alucinación o calidad multilingüe específicos de este fine-tune; hereda los del modelo base, que pueden verse alterados por el ajuste.
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable de Meta) y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue en producción.
- Modelo de investigación sin mantenimiento aparente: 0 descargas, 0 likes y sin pipeline declarado; no hay garantía de soporte.
- El nombre sugiere un dominio muy restringido (ALFWorld); su uso fuera de ese contexto no está validado.
- No se declaran idiomas soportados, por lo que el comportamiento en castellano no está garantizado más allá de lo que herede del modelo base.
- El repositorio no incluye el estado del optimizador, lo que limita la reanudación exacta del entrenamiento sin acceso a la máquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
