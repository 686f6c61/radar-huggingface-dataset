# sunshy-1/LoopedSpec-Bench

## Resumen

LoopedSpec-Bench es un repositorio de pesos y artefactos de investigación publicado por el usuario sunshy-1 en Hugging Face, asociado al artículo "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers" (arXiv:2612.41996). No se trata de un modelo de lenguaje generativo en sí, sino de un banco de modelos borrador (draft models) para decodificación especulativa, entrenados sobre modelos objetivo concretos: Ouro-1.4B, Ouro-2.6B (ambos de ByteDance) e Inkling-2-Mini (de thinkingmachines).

El problema que aborda es la desaceleración de la decodificación especulativa en transformers "looped", donde el mismo bloque se aplica repetidamente, lo que complica el diseño de borradores eficientes. La colección propone tres variantes de borrador (DFlash, DSpark y LoopAhead) que se evalúan con tareas como GSM8K midiendo speedup frente a decodificación autorregresiva y longitud media de aceptación, tanto en peticiones individuales como con continuous batching.

El repositorio ocupa 3,4 GB y contiene carpetas con los pesos safetensors de los borradores, además de instrucciones de descarga y evaluación. Es relevante como referencia técnica para quien quiera acelerar la inferencia de modelos Ouro o Inkling-2-Mini con decodificación especulativa, aunque no es un modelo listo para usar como asistente directo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers looped (modelos objetivo); modelos borrador específicos para decodificación especulativa (DFlash, DSpark, LoopAhead) |
| Parametros totales | No disponible (el repo ocupa 3,4 GB, sin desglose por artefacto) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tags: safetensors, pytorch) |

## Arquitectura y entrenamiento

Los modelos objetivo declarados son Ouro-1.4B, Ouro-2.6B (ByteDance) e Inkling-2-Mini (thinkingmachines), todos del tipo "looped transformer". Sobre ellos se entrenan borradores especulativos con tres enfoques distintos: DFlash, DSpark y LoopAhead. DFlash está disponible para los tres objetivos; DSpark para Ouro-1.4B y Ouro-2.6B; y LoopAhead solo para Inkling-2-Mini. Adicionalmente se menciona que DDTree reutiliza los pesos de DFlash para el mismo objetivo.

La model card no detalla número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. El material disponible indica que el entrenamiento y la evaluación se documentan en el repositorio de GitHub del proyecto (github.com/sunshy-1/LoopedSpec-Bench) y en el artículo arXiv:2612.41996. La innovación descrita es el propio diseño de borradores para transformers looped, una familia donde la decodificación especulativa presenta dificultades adicionales respecto a transformers estándar.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa sobre modelos Ouro-1.4B, Ouro-2.6B e Inkling-2-Mini.
- Tres variantes de borrador: DFlash, DSpark y LoopAhead, según objetivo.
- Evaluación en tareas como GSM8K con métricas de speedup y longitud media de aceptación.
- Soporte para peticiones individuales y continuous batching.
- Compatibilidad con librerías de inferencia basadas en PyTorch/safetensors.
- No se documentan capacidades de generación, visión, tool calling, agentes ni multilingüismo propias: el artefacto es un componente de aceleración, no un modelo de propósito general.

## Casos de uso

- Aceleración de inferencia de Ouro-1.4B en entornos de investigación: cargando el borrador DFlash o DSpark junto al objetivo, se puede medir el speedup en tareas como GSM8K antes de desplegar el modelo en un servicio interno.
- Evaluación comparativa de estrategias de decodificación especulativa: el repo permite contrastar DFlash, DSpark y, en Inkling-2-Mini, LoopAhead bajo las mismas condiciones de prompts y batching.
- Investigación sobre transformers looped: base para reproducir los resultados de arXiv:2612.41996 y extender el estudio a otros modelos looped.
- Servicios de generación de bajo perfil con continuous batching: el batching continuo documentado permite evaluar si el speedup se mantiene en cargas concurrentes, lo que interesa a equipos con GPUs modestas.
- Integración en pipelines de despliegue PyTorch: los pesos en safetensors se integran con servidores de inferencia que soporten decodificación especulativa basada en borradores separados.
- Referencia académica y docente: útil para explicar cómo funciona la decodificación especulativa y por qué los transformers looped requieren borradores específicos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que se reportan speedup sobre decodificación autorregresiva y longitud media de aceptación (single request y continuous batching), pero no incluye las cifras. No se inventan valores.

## Requisitos de hardware

- El repositorio pesa 3,4 GB, lo que sugiere requisitos de VRAM moderados para los borradores, pero no se especifica desglose por artefacto.
- El modelo objetivo (Ouro-1.4B, Ouro-2.6B o Inkling-2-Mini) debe cargarse en paralelo; su VRAM depende del tamaño y cuantización elegidos, datos no disponibles en esta ficha.
- GPU recomendadas: no disponibles de forma explícita; por tamaño de los objetivos, caben presumiblemente en GPUs consumer con 8–24 GB según cuantización, pero no hay confirmación oficial.
- Despliegue: la model card cita código PyTorch y comandos de descarga `hf download`; la librería de inference concreta (vLLM, llama.cpp, TGI) no se especifica.
- Latencia y throughput: no disponibles numéricamente; la evaluación propuesta mide speedup y aceptación, pero sin cifras publicadas en la información recibida.

## Comparativa con modelos similares

No disponible. La información recibida no incluye modelos comparables ni resultados de los propios borradores frente a alternativas.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de propósito general; no debe usarse como asistente directamente.
- Licencia no especificada: no se puede asumir uso comercial ni redistribución.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- No se indica la ventana de contexto de los modelos objetivo en el material recibido.
- Depende de versiones concretas de los pesos base (se citan commits específicos de Ouro-1.4B, Ouro-2.6B e Inkling-2-Mini), por lo que cambios en el base model pueden romper la compatibilidad.
- El repositorio mezcla artefactos originales (tres DFlash y dos DSpark) con nuevas cabeceras (LoopAhead) publicadas por separado; conviene revisar qué carpeta corresponde a cada uso.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/sunshy-1/LoopedSpec-Bench
- Colección con los seis borradores: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Repositorio de código y evaluación: https://github.com/sunshy-1/LoopedSpec-Bench
- Paper (arXiv:2612.41996): https://arxiv.org/abs/2612.41996
- Ouro-1.4B (base): https://huggingface.co/ByteDance/Ouro-1.4B
- Ouro-2.6B (base): https://huggingface.co/ByteDance/Ouro-2.6B
- Inkling-2-Mini (base): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borradores DFlash y DSpark de Ouro-1.4B: https://huggingface.co/sunshy-1/Ouro-1.4B-DFlash, https://huggingface.co/sunshy-1/Ouro-1.4B-DSpark
- Borradores DFlash y DSpark de Ouro-2.6B: https://huggingface.co/sunshy-1/Ouro-2.6B-DFlash, https://huggingface.co/sunshy-1/Ouro-2.6B-DSpark
- Borradores de Inkling-2-Mini: https://huggingface.co/sunshy-1/Inkling-2-Mini-DFlash, https://huggingface.co/sunshy-1/Inkling-2-Mini-LoopAhead
