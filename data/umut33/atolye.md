# umut33/atolye

## Resumen

Atolye es un ajuste fino (fine-tune) publicado en Hugging Face por el usuario umut33, derivado del modelo cuantizado en 4 bits `unsloth/Phi-3.5-mini-instruct-bnb-4bit`. Se distribuye como un modelo de generación de texto conversacional orientado exclusivamente al idioma inglés y bajo licencia Apache 2.0. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica la propia model card.

El modelo hereda la arquitectura transformer de la familia Phi-3.5-mini de Microsoft, aunque la ficha del repositorio no documenta los detalles del proceso de ajuste ni los datos utilizados. El repositorio ocupa 8,2 GB y se publica en formato safetensors con cuantización bitsandbytes de 4 bits, lo que permite ejecutarlo en GPU de consumo con requisitos moderados de VRAM.

Su relevancia es limitada: cuenta con 92 descargas y 0 me gusta en el momento de la consulta, y la model card es mínima. Resulta útil como ejemplo de ajuste fino rápido con Unsloth sobre un modelo pequeño cuantizado, pero no hay información pública sobre benchmarks, dataset de entrenamiento ni casos de uso validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama/Phi, según etiquetas del repositorio); detalles no disponibles |
| Parametros totales | no disponible (el recuento sin verificar no se debe usar para inferir tamaño) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bitsandbytes); el repositorio pesa 8,2 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `unsloth/Phi-3.5-mini-instruct-bnb-4bit`, que a su vez es una versión cuantizada en 4 bits del modelo Phi-3.5-mini-instruct. La model card etiqueta el modelo como "llama", pero no detalla la arquitectura exacta, el número de capas, la dimensión de los estados ocultos ni la ventana de contexto. La cuantización en 4 bits con bitsandbytes se hereda del modelo base.

El entrenamiento se realizó con Unsloth y TRL, según la propia model card, que menciona un entrenamiento "2x más rápido" con Unsloth. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. No hay información sobre innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en inglés y conversación multi-turno (etiqueta `conversational`).
- Hereda las capacidades del modelo base Phi-3.5-mini-instruct, aunque no se documentan resultados específicos del ajuste.
- Compatible con `text-generation-inference` y `transformers`.
- Soporte de tool calling y function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles según la información proporcionada.

## Casos de uso

- Generación de texto conversacional en inglés: el modelo puede utilizarse como asistente de chat básico en aplicaciones donde se requiera un modelo pequeño cuantizado en 4 bits y con licencia Apache 2.0.
- Prototipado rápido de aplicaciones de NLP: al estar cuantizado en 4 bits, permite experimentar con inferencia en GPU de consumo sin gran infraestructura.
- Ejemplo educativo de ajuste fino con Unsloth y TRL: el repositorio sirve como referencia para reproducir flujos de fine-tuning eficientes sobre modelos pequeños.
- Despliegue ligero con text-generation-inference: la etiqueta `endpoints_compatible` indica compatibilidad con endpoints gestionados de Hugging Face.
- Generación de texto en pipelines de pruebas: adecuado para validar integraciones con la API de transformers antes de escalar a modelos mayores.
- Aplicaciones de bajo tráfico: con 92 descargas y sin benchmarks publicados, su uso en producción requiere validación previa por parte del equipo adoptante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 8,2 GB y los pesos están cuantizados en 4 bits con bitsandbytes, lo que sugiere un requisito reducido, aunque no se puede cuantificar con precisión sin conocer el número de parámetros.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí, dado el formato de 4 bits y el tamaño del repositorio, pero no se confirma en la información proporcionada.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| umut33/atolye | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Phi-3.5-mini-instruct-bnb-4bit | no disponible en la información | no disponible en la información | Apache 2.0 (heredada) | Hugging Face |
| Phi-3.5-mini-instruct (original) | no disponible en la información | no disponible en la información | MIT (según ficha original, no verificada aquí) | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa rigurosa de rendimiento, contexto o parámetros frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste fino sin dataset público, no se pueden evaluar.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base Phi-3.5-mini es un modelo pequeño, con riesgo inherente de alucinación.
- Limitaciones de contexto o idioma: solo inglés; la ventana de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, aunque conviene verificar las obligaciones de atribución.
- Caveat para producción: la model card es mínima, no hay benchmarks ni dataset de entrenamiento publicados, y el modelo tiene pocas descargas (92) y 0 me gusta, por lo que requiere evaluación propia antes de adoptarlo.
- El repositorio cuenta con 8,2 GB, lo que puede deberse a artefactos de entrenamiento o checkpoints intermedios; no se especifica su contenido.

## Enlaces

- Hugging Face: https://huggingface.co/umut33/atolye
- Modelo base: https://huggingface.co/unsloth/Phi-3.5-mini-instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
