# ReadyArt/Dark-Craving-30B-v3.0-LoRA

## Resumen
Dark-Craving-30B-v3.0-LoRA es un adaptador LoRA publicado por el usuario ReadyArt sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Está orientado a generación de texto conversacional en inglés con contenido para adultos, roleplay y narrativa explícita (ERP), con etiquetas de "unaligned" y "nsfw". El repositorio ocupa 3,4 GB y se distribuye en formato safetensors con licencia Apache 2.0, aunque el acceso está marcado como no apto para todos los públicos.

El adaptador no es un modelo autónomo: requiere cargar el modelo base de 30 000 millones de parámetros y aplicar los pesos LoRA encima. Su relevancia es acotada y de nicho: sirve como ejemplo de ajuste fino ligero sobre un modelo grande para especializar el estilo conversacional, y resulta útil únicamente para quienes ya trabajan con el modelo base y necesitan un comportamiento más permisivo y centrado en roleplay adulto.

No hay información pública sobre datos de entrenamiento, número de tokens, hiperparámetros del LoRA ni evaluaciones de calidad. El modelo se creó y actualizó el 29 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (tipo exacto del base no disponible) |
| Parametros totales | No disponible (modelo base de 30B; el adaptador pesa 3,4 GB en el repo) |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA (base_model_relation: adapter) pensado para aplicarse sobre meta-models/Muse-Glimmer-1.5-30B, un modelo de 30 000 millones de parámetros. La ficha del adaptador no detalla la arquitectura del modelo base (si es denso o Mixture of Experts, si usa atención estándar o variantes lineales, ni sus dimensiones de capas), por lo que estos extremos quedan como no disponibles.

Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset, el rango y el alpha del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Las etiquetas indican una especialización hacia roleplay, contenido explícito y comportamiento "unaligned", pero no hay información técnica verificable sobre el proceso de ajuste.

## Capacidades
- Generación de texto conversacional en inglés con estilo narrativo y de roleplay.
- Soporte declarado de instrucciones (etiqueta "instruct") y de diálogo multi-turno.
- Contenido para adultos explícito (ERP), con etiquetas nsfw, explicit y mature.
- Comportamiento "unaligned", es decir, con menor adherencia a filtros de seguridad estándar.
- No se documentan capacidades de razonamiento matemático, generación de código, visión, audio, tool calling ni uso de etiquetas think.
- Capacidad multilingüe no disponible: el modelo solo declara inglés.

## Casos de uso
- Roleplay conversacional para adultos: el adaptador aplica un estilo narrativo más permisivo sobre el modelo base, adecuado para entornos privados de ficción interactiva.
- Ficción interactiva y narrativa ramificada: puede generar continuaciones de historias con tono maduro y coherencia de personaje, siempre que la ventana de contexto del modelo base lo permita.
- Simulación de personajes en proyectos personales: útil para prototipos de chatbots de rol con personalidad definida por prompt.
- Investigación sobre alineamiento y filtros de seguridad: permite estudiar cómo un ajuste LoRA modifica el comportamiento de rechazo respecto al modelo base.
- Evaluación de técnicas LoRA: sirve como caso práctico para medir el impacto de un adaptador de 3,4 GB sobre un modelo de 30B en tareas conversacionales.
- No es adecuado para producción comercial orientada al público general, atención al cliente ni aplicaciones sujetas a políticas de contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador LoRA por sí solo no puede ejecutarse; hay que cargar el modelo base de 30B, lo que exige VRAM equivalente a un modelo de ese tamaño.
- En precisión FP16/BF16, un modelo de 30B requiere del orden de 60 GB de VRAM, por lo que necesita GPU de clase A100 80 GB, H100 o varias GPU.
- Con cuantización de 4 bits, la estimación ronda los 16-18 GB de VRAM, lo que puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB); con 8 bits, en torno a 30-35 GB, fuera de GPU de consumo.
- Opciones de despliegue: vLLM o TGI para servir el base con adaptadores LoRA; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, cualquier adaptador LoRA sobre un modelo de 30B comparte los requisitos de hardware del base; no se dispone de alternativas concretas evaluadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dark-Craving-30B-v3.0-LoRA | Base 30B (adaptador) | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Contenido para adultos y etiqueta "not-for-all-audiences": no apto para menores ni para entornos públicos.
- Comportamiento "unaligned": menor adherencia a filtros de seguridad, con riesgo de generar contenido inapropiado o no solicitado.
- Riesgo de alucinación no evaluado; no hay benchmarks ni pruebas de calidad publicadas.
- Solo inglés; no hay soporte multilingüe declarado.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial puede verse condicionado por la licencia y las políticas del modelo base y por las políticas de contenido de la plataforma.
- Dependencia obligatoria del modelo base meta-models/Muse-Glimmer-1.5-30B; sin él el adaptador es inutilizable.
- Sin descargas ni validación comunitaria: no hay evidencia de estabilidad ni de reproducibilidad.
- Longitud de contexto y cuantizaciones soportadas no documentadas; hay que verificarlas en la ficha del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
