# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.2000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.2000.5052 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación asociado a un proyecto de entrenamiento por refuerzo o aprendizaje por experiencia imaginada (repositorio github.com/patrickamadeus/imagined-experience), no de un modelo de propósito general listo para producción. El nombre codifica la configuración del experimento: tarea WebShop, arquitectura Llama-3.2-3B, identificador de ejecución SRq38, batch size 4, paso de schedule 2 y checkpoint en el paso 2000 de un total de 5052.

El modelo conserva la arquitectura y el tamaño del base: 3.606.752.256 parámetros en formato safetensors, lo que corresponde a la variante de 3B de la familia Llama 3.2. El repositorio ocupa 7,2 GB, coherente con pesos en precisión completa o semi-precisa más el directorio `resume/` que contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git. No se publican métricas de rendimiento, idiomas soportados ni detalles del dataset en la información disponible.

La relevancia de esta ficha es limitada fuera del contexto de investigación: se trata de un checkpoint intermedio (paso 2000 de 5052) de un experimento concreto, con cero descargas y cero likes en el momento de la consulta. Resulta útil como referencia para reproducir experimentos de ajuste fino sobre Llama 3.2 3B Instruct en entornos de agente tipo WebShop, pero no debe confundirse con un modelo publicado y validado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 3B Instruct soporta 128k, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE, del que hereda la arquitectura y el tokenizador. El ajuste fino se realizó sobre este base con una configuración identificada como SRq38, batch size 4 y un schedule de 5.052 pasos, del cual este repositorio contiene los pesos en el paso 2.000. El nombre del repositorio y la rama `repro/srreal` del proyecto imagined-experience sugieren un entrenamiento orientado a tareas de agente en el entorno WebShop, probablemente con alguna forma de aprendizaje por refuerzo o experiencia imaginada (las siglas ILSR aparecen en el identificador).

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o reward modeling. El autor indica explícitamente que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad pero no aporta detalles adicionales en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del base Llama-3.2-3B-Instruct.
- Capacidad esperada de seguir instrucciones y mantener conversaciones multi-turno, sujeta a la posible degradación introducida por el ajuste fino específico.
- Posible especialización en tareas de agente dentro del entorno WebShop (navegación, selección de productos, interacción con la tienda), aunque no se documenta explícitamente en la model card.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el base Llama 3.2 Instruct lo soporta, pero el ajuste fino puede haber alterado esta capacidad.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles; el base es solo texto.

## Casos de uso

- Reproducción de experimentos de investigación: el repositorio incluye `resume/` con configuración, hashes de dataset y commit de git, lo que permite replicar exactamente el entrenamiento hasta el paso 2.000 y comparar con el checkpoint final.
- Estudio de dinámicas de ajuste fino sobre Llama 3.2 3B: al ser un checkpoint intermedio de un schedule de 5.052 pasos, sirve para analizar la evolución del modelo durante el entrenamiento y detectar puntos de sobreajuste o colapso.
- Evaluación de agentes en WebShop: si el ajuste se orientó a este entorno, el modelo puede emplearse como baseline para medir tasas de éxito en tareas de compra simulada, comparándolo con el base sin ajustar.
- Análisis de degradación de capacidades generales: permite estudiar cuánto pierde un modelo instruct de 3B tras un ajuste fino intensivo en una tarea concreta, útil para investigar olvido catastrófico.
- Docencia y formación: como ejemplo práctico de artefacto de fine-tuning con trazabilidad completa (configuración, hashes, commit), adecuado para enseñar buenas prácticas de reproducibilidad.
- Punto de partida para ajustes posteriores: investigadores que quieran continuar el entrenamiento desde el paso 2.000 pueden cargar estos pesos y reanudar el schedule, aunque necesitarán reconstruir el estado del optimizador por su cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados): alrededor de 2-2,5 GB de pesos, con 4-6 GB totales.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en cuantización 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se convierten los pesos a GGUF; el repositorio solo publica safetensors, por lo que la conversión es responsabilidad del usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.2000.5052 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128k | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, validado y documentado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de tamaño similar con licencia MIT |

## Limitaciones y advertencias

- Checkpoint intermedio: representa el paso 2.000 de 5.052, por lo que no es el modelo final del experimento y su rendimiento puede ser inferior al del checkpoint completo.
- Sin métricas publicadas: no hay benchmarks, evaluaciones ni comparaciones que permitan estimar su calidad real.
- Sin documentación de dataset ni de metodología de entrenamiento más allá de la configuración en `resume/`.
- Riesgo de olvido catastrófico: el ajuste fino intensivo sobre una tarea específica (WebShop) puede degradar capacidades generales del base, como el razonamiento abierto o el multilingüismo.
- Riesgo de alucinación: inherente a los modelos de 3B y potencialmente agravado por el ajuste fino en un dominio estrecho.
- Idiomas soportados no documentados; se desconoce si conserva el multilingüismo del base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse la Llama 3.2 Community License antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.
- No apto para producción sin evaluación previa: la falta de benchmarks y de documentación desaconseja su uso directo en sistemas reales.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento de forma exacta sin reconstruirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.2000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto (según model card): https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción (según model card): repro/srreal en el repositorio anterior
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
