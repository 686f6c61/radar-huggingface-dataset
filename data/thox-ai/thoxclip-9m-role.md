# Thox-ai/ThoxClip-9M-role

## Resumen

ThoxClip-9M-role (publicado internamente como ThoxRole-9M-B) es un modelo de lenguaje de 8.917.248 parámetros desarrollado por THOX.ai, orientado a un rol muy concreto: actuar como "modelo de rol de dispositivo" para la persona ThoxClip, un dispositivo de hardware de la propia compañía. No es un modelo de propósito general: gestiona comandos locales, responde a preguntas sobre su propia identidad y delega explícitamente cualquier petición que quede fuera de ese ámbito en lugar de inventar una respuesta.

Técnicamente es un modelo ternario BitNet b1.58, con el 76,4 % de sus pesos restringidos al conjunto {-1, 0, +1}, entrenado desde cero (sin modelo base externo) y afinado posteriormente sobre el corpus de rol propietario de ThoxClip. Se distribuye únicamente en formato GGUF con cuantización TQ1_0 (5.933.152 bytes) y en un artefacto propietario TERN1 para el runtime de dispositivo (4.420.028 bytes), lo que refleja su vocación de despliegue en el borde y no en servidores.

Su relevancia es acotada pero ilustrativa: es un ejemplo de modelo de rol ultrapequeño empaquetado junto a un ecosistema de hardware (ThoxAir, ThoxMini, ThoxClip, ThoxUltra, ThoxKey) y a una pila de software propia (ThoxOS, MeshStack). No compite con modelos de propósito general; su interés está en el enfoque de cuantización ternaria extrema y en la disciplina de "delegar antes que alucinar".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ternario BitNet b1.58 (según model card; detalles de capas y atención no disponibles) |
| Parámetros totales | 8.917.248 (9M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | TQ1_0 (ternaria, GGUF); artefacto TERN1 propietario |
| Idiomas soportados | Inglés (entrenamiento mayoritariamente en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (TQ1_0) y TERN1 |

## Arquitectura y entrenamiento

El modelo es un transformer con pesos ternarios según el esquema BitNet b1.58, en el que el 76,4 % de los pesos toma valores en {-1, 0, +1}. Esta restricción permite representaciones de muy baja precisión y un tamaño de artefacto de apenas 5,9 MB en GGUF, lo que lo hace apto para ejecutarse en hosts con 4 GB o más de RAM según la propia model card. No se detallan en la información disponible el número de capas, la dimensión del modelo, el mecanismo de atención ni la longitud de contexto.

El entrenamiento parte de ThoxMicro-1bit-9M, un modelo THOX entrenado desde cero (sin base externa) y publicado también bajo Apache-2.0, sobre el que se aplica un fine-tune con el corpus de rol propio de ThoxClip. La model card menciona que los datos de entrenamiento incluyeron TinyStories (bajo licencia CDLA-Sharing-1.0), pero no especifica el número de tokens, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá de la cuantización ternaria.

## Capacidades

- Generación de texto breve y conversacional en inglés, limitada al rol de dispositivo.
- Ejecución de comandos locales definidos por el ecosistema ThoxClip.
- Respuesta a preguntas de identidad (el modelo se nombra a sí mismo cuando se le pregunta).
- Delegación explícita de peticiones fuera de su ámbito, en lugar de generar una respuesta inventada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe muy limitada: solo inglés declarado, con calidad inferior en otros idiomas según la propia model card.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Asistente de identidad del dispositivo: responde a preguntas del tipo "¿quién eres?" o "¿qué puedes hacer?" dentro del ecosistema ThoxClip, usando su corpus de rol específico.
- Ejecución de comandos locales en el host emparejado: interpreta y despacha comandos predefinidos del dispositivo, con el modelo corriendo en el teléfono u host asociado y no en el clip.
- Enrutado con delegación: actúa como primera capa que reconoce cuándo una petición excede su ámbito y la deriva a un modelo mayor, reduciendo el riesgo de respuestas inventadas en el borde.
- Demostración de inferencia ternaria en hardware de gama baja: sirve como banco de pruebas para validar pipelines BitNet b1.58 con llama.cpp en dispositivos con 4 GB de RAM o menos.
- Prototipado de personas de dispositivo: útil para equipos que diseñan la capa conversacional de un wearable o accesorio IoT y necesitan un modelo mínimo con comportamiento controlado.
- Investigación sobre calibración y abstención: su política de "deferir antes que responder" lo hace útil para estudiar patrones de abstención en modelos ultrapequeños.
- Pruebas de integración en ThoxOS y MeshStack: validación del artefacto TERN1 en el runtime propietario antes de desplegar modelos mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay ningún resultado THOX GATE49 publicado para este modelo y que el rendimiento en hardware objetivo no se ha medido, por lo que no se aporta ninguna cifra de throughput ni de latencia.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF TQ1_0 ocupa 5,93 MB; el artefacto TERN1, 4,42 MB. La model card indica un host con 4 GB o más de RAM para ThoxKey.
- GPU recomendadas: no se especifican; por tamaño, la inferencia es viable en CPU.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en sistemas embebidos; no se detalla compatibilidad concreta.
- Opciones de despliegue: llama.cpp mediante `llama-cli` con el GGUF ternario. Ollama y LM Studio no pueden cargar GGUF ternarios según la model card, aunque se menciona `ollama run Thox-ai/thoxrole-9m-b` como ruta de plataforma, lo que conviene verificar. El artefacto TERN1 requiere el runtime de dispositivo de THOX.
- Latencia y throughput: no disponibles; no se han medido en hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxClip-9M-role | 9M | No disponible | Ternaria (TQ1_0, TERN1) | Apache-2.0 | Hugging Face, Ollama (según card) |
| ThoxMicro-1bit-9M (base) | 9M | No disponible | Ternaria | Apache-2.0 | Hugging Face |
| Modelos TinyStories típicos (~1-15M) | 1-15M | Variable | FP16/INT8 habitualmente | Variable | Hugging Face |
| BitNet b1.58 de referencia (Microsoft) | 700M-3.9B | 2048 típicamente | Ternaria | MIT (código) / variable | Hugging Face, paper |

La comparación con modelos de la misma categoría es difícil porque no hay benchmarks publicados para ThoxClip-9M-role. Frente a los modelos TinyStories habituales, la diferencia principal es la cuantización ternaria nativa y el enfoque en un rol de dispositivo cerrado; frente a las implementaciones de referencia de BitNet b1.58, la escala es dos órdenes de magnitud menor.

## Limitaciones y advertencias

- Modelo de rol muy estrecho: delega en lugar de responder cualquier petición fuera de los comandos locales, por lo que no sirve como asistente general.
- Sesgos: refleja los datos de entrenamiento, mayoritariamente en inglés; la calidad en otros idiomas es inferior según la propia model card.
- Riesgo de alucinación: la card afirma que el modelo difiere antes que inventar, pero no hay evaluación publicada que lo cuantifique.
- Sin benchmarks: no hay resultados GATE49 ni métricas de ningún tipo, lo que impide evaluar su calidad de forma objetiva.
- Rendimiento en hardware objetivo no medido: no se aporta ninguna cifra de latencia ni throughput.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos de entrenamiento incluyen TinyStories bajo CDLA-Sharing-1.0, licencia que gobierna el dataset y no el modelo; conviene revisar implicaciones para uso comercial.
- Compatibilidad limitada: los GGUF ternarios no cargan en Ollama ni LM Studio según la card, lo que restringe las herramientas de despliegue.
- Uso fuera de ámbito: la card excluye explícitamente decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana, así como el control no supervisado de dispositivos físicos sin paso de confirmación.
- Estado de investigación: la propia card lo etiqueta como modelo de investigación, no como producto listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-9M-role
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Whitepapers y datasets THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Especificaciones de dispositivos: https://www.thox.ai
- Programa para desarrolladores: https://www.thox.ai/developers
