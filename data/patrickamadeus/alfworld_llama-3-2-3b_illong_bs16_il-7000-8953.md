# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.7000.8953

## Resumen

El modelo `alfworld_Llama-3.2-3B_ILlong_bs16_IL.7000.8953` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 7.000 de un total de 8.953 pasos planificados, dentro de un experimento denominado `srralfillong` con la rama `IL` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas del entorno ALFWorld (un benchmark de agentes embodied para manipulación de objetos en entornos domésticos simulados).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales y pesos en formato safetensors. No se trata de un modelo MoE ni de una arquitectura híbrida: es un transformer denso convencional. Al ser un checkpoint de investigación sin model card detallada, la información sobre datos de entrenamiento, hiperparámetros y resultados es muy limitada.

La relevancia de este modelo es principalmente experimental: sirve como referencia para reproducir el pipeline de entrenamiento del autor y para estudiar el efecto del ajuste fino prolongado sobre tareas de agente en ALFWorld. No está pensado para uso en producción ni para aplicaciones generales, y su licencia Llama 3.2 impone las restricciones habituales de Meta para modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Llama 3.2 3B Instruct, 128k tokens segun la model card original de Meta, aunque no confirmado para este fine-tuning) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (heredados del base, presumiblemente multilingue, sin confirmar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Llama 3.2 3B Instruct de Meta, un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE. El checkpoint publicado corresponde al paso 7.000 de un schedule de 8.953 pasos, dentro de un experimento identificado como `srralfillong`, brazo `IL`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del run sugiere un entrenamiento orientado a ALFWorld con una variante "long" del bucle de interacción, probablemente con secuencias de contexto más largas o episodios de agente extendidos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. El autor indica que los pesos publicados son solo los del modelo, mientras que el estado del optimizador permanece en la máquina de entrenamiento; el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredados del base Llama 3.2 3B Instruct.
- Capacidad esperada de seguir instrucciones conversacionales, aunque el fine-tuning sobre ALFWorld puede haber desplazado la distribución hacia tareas de agente.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el base Llama 3.2 3B Instruct lo soporta de forma limitada.
- Razonamiento multi-paso y uso de agentes: el nombre del run sugiere entrenamiento específico para tareas de agente en ALFWorld, pero no hay evaluación publicada.
- Capacidades multilingües: no confirmadas; presumiblemente heredadas del base, sin datos específicos.
- Modo "thinking" o vision: no disponible; el base Llama 3.2 3B Instruct no incluye visión ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o comparar el entrenamiento del run `srralfillong` en la rama `repro/srreal`, usando la configuración y hashes del directorio `resume/`.
- Estudio de dinámicas de fine-tuning prolongado: al ser un checkpoint intermedio (paso 7.000 de 8.953), sirve para analizar cómo evoluciona el modelo a lo largo del entrenamiento y comparar con el checkpoint final.
- Evaluación en ALFWorld: el modelo puede emplearse como política de agente en entornos domésticos simulados, aunque no hay resultados publicados que confirmen su rendimiento.
- Baseline para experimentos de agentes embodied: útil como punto de partida para comparar variantes de entrenamiento (por ejemplo, `IL` frente a otras ramas del repositorio).
- Análisis de degradación o especialización: permite estudiar si el fine-tuning sobre tareas de agente degrada capacidades generales del base Instruct, comparando respuestas en tareas de texto libre.
- Docencia y divulgación: ejemplo práctico de fine-tuning de un modelo pequeño (3B) sobre un benchmark de agentes, con trazabilidad completa de configuración y datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa de 9-11 GB en función de la longitud de contexto).
- VRAM estimada en cuantización de 8 bits: ~4 GB de pesos; en 4 bits: ~2 GB de pesos (requiere cuantización manual, ya que no se publican versiones GGUF/AWQ/GPTQ).
- GPU recomendadas: A100 40GB, H100, L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4070 (12 GB) con cuantización a 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), transformers con `accelerate`.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.7000.8953 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face, uso comercial permisivo |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face, uso comercial permisivo |

El modelo comparado se distingue por ser un checkpoint de investigación sin evaluación publicada, mientras que las alternativas cuentan con benchmarks extensos y licencias más permisivas (Apache 2.0, MIT) para uso comercial.

## Limitaciones y advertencias

- Modelo de investigación sin model card detallada: no hay información sobre datos de entrenamiento, sesgos o evaluación de seguridad.
- Riesgo de alucinación: heredado del base Llama 3.2 3B Instruct, potencialmente agravado por el fine-tuning sobre tareas de agente.
- Especialización probable en ALFWorld: el modelo puede haber perdido capacidades generales de conversación o instrucciones respecto al base.
- Contexto e idiomas no confirmados: no se garantiza el soporte multilingüe ni la ventana de 128k del base.
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable de Meta) y obligaciones de atribución; no es una licencia de código abierto permisiva.
- Checkpoint intermedio: no es el modelo final del entrenamiento (paso 7.000 de 8.953), por lo que su rendimiento puede no representar el óptimo del run.
- Sin versiones cuantizadas oficiales: requiere conversión manual para despliegue en llama.cpp u Ollama.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.7000.8953
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
