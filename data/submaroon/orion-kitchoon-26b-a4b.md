# SubMaroon/Orion-Kitchoon-26B-A4B

## Resumen

Orion-Kitchoon-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario SubMaroon en Hugging Face. Se trata de un merge de pesos que combina el modelo Orion-26B-A4B-v1.1 de TheDrummer (mantenido íntegro) con un LoRA de Kitchoon aplicado sobre las capas 10 a 29 con un factor de 0.32. El resultado conserva la arquitectura y el tamaño del modelo base: aproximadamente 25.800 millones de parámetros totales, con unos 4.000 millones activos por token según la convención de nomenclatura A4B.

El modelo está orientado a roleplay y conversación creativa en inglés, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. La relevancia práctica es limitada: el propio autor indica en la model card que el merge fue en gran medida infructuoso, por lo que el interés principal es el de un experimento de fusión de pesos más que el de un modelo listo para producción.

No hay información publicada sobre datos de entrenamiento, benchmarks, longitud de contexto o proceso de alineación. Toda la ficha se basa en los metadatos del repositorio y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Gemma 4 según tags |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmación oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; al ser safetensors, admite conversión a GGUF/AWQ por herramientas externas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 51,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Orion-26B-A4B-v1.1, un transformer de mezcla de expertos asociado a la familia Gemma 4 según las etiquetas del repositorio, con 25.805.936.206 parámetros totales. No se dispone de información sobre el número de expertos, la dimensión de las capas, el vocabulario ni la ventana de contexto efectiva.

No hubo entrenamiento adicional: el proceso es una fusión de pesos (merge). Según la model card, se parte de Orion 26B A4B v1.1 "mantenido a plena intensidad" y se le añade el LoRA OV de Kitchoon en las capas 10 a 29 con un factor de 0.32, sin modificar ningún otro componente. El autor declara explícitamente que el merge fue en su mayor parte fallido, por lo que no se documentan mejoras medibles en capacidades, alineación ni estilo. No hay información sobre RLHF, DPO ni composición del dataset original.

## Capacidades

- Generación de texto en inglés, con orientación declarada a roleplay y diálogo creativo.
- Conversación multi-turno y mantenimiento de personajes, heredado del modelo base.
- Razonamiento y código: no documentados específicamente para este merge; se asumen las capacidades del base Orion, sin verificación.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.
- El autor advierte que el merge no produjo los efectos buscados, por lo que no cabe esperar capacidades nuevas respecto al base.

## Casos de uso

- Experimentación con merges de pesos: sirve como caso de estudio de cómo un LoRA aplicado a un rango de capas (10-29) con factor 0.32 afecta a un MoE de 26B; útil para investigadores que estudien técnicas de fusión.
- Roleplay y escritura creativa en inglés: el modelo base Orion está orientado a narrativa y personajes, y este merge conserva esa base íntegra, por lo que puede usarse en prototipos de chatbots de ficción.
- Evaluación comparativa de variantes: al existir los dos modelos origen (Orion v1.1 y Kitchoon V2), permite medir el impacto del merge en pruebas A/B controladas.
- Generación de diálogos para datasets sintéticos: con la licencia Apache 2.0 se puede usar para producir corpus conversacionales en inglés sin restricciones de atribución.
- Despliegue en infraestructura propia de bajo coste relativo: al ser un MoE con ~4B activos estimados, la inferencia es más barata que un denso de 26B, lo que facilita servir variantes experimentales en GPUs de gama alta consumer.
- Base para nuevos merges comunitarios: su licencia permisiva y su tamaño lo convierten en material de partida para otras fusiones experimentales.
- No se recomienda como modelo de producción para atención al cliente, código o tareas de precisión: no hay benchmarks ni garantías de calidad, y el propio autor califica el merge de fallido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, los 25,8B parámetros ocupan aproximadamente 51,6 GB de pesos, por lo que se necesitan GPUs de 80 GB (A100, H100) o varias GPUs con tensor parallelism.
- Cuantización a 8 bits: ~26 GB de pesos, viable en una RTX 4090 de 24 GB solo con offloading parcial o en una A6000 de 48 GB.
- Cuantización a 4 bits: ~13-15 GB de pesos, cabe en una RTX 4090 (24 GB) o RTX 3090 con margen para contexto moderado.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; RTX 4090, RTX 3090 o A6000 para cuantización 4-8 bits.
- Opciones de despliegue: vLLM y TGI para servir en FP16/BF16 en servidores; llama.cpp y Ollama tras convertir los pesos a GGUF; también es posible usar transformers con accelerate y offloading.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B activos estimados, el throughput debería ser superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Orion-Kitchoon-26B-A4B | 25,8B totales (MoE) | no disponible | Apache 2.0 | Hugging Face, 41 descargas | Merge experimental; autor lo califica de fallido |
| TheDrummer/Orion-26B-A4B-v1.1 | ~26B (MoE) | no disponible | no disponible en esta ficha | Hugging Face | Modelo base íntegro, orientado a roleplay |
| SubMaroon/Kitchoon-V2-26B-A4B | ~26B (MoE) | no disponible | no disponible en esta ficha | Hugging Face | Fuente del LoRA OV aplicado en el merge |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estas variantes.

## Limitaciones y advertencias

- El autor declara que el merge fue en su mayor parte infructuoso; no hay evidencia de que mejore al modelo base.
- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No hay benchmarks publicados: se desconoce su rendimiento en MMLU, HumanEval, GSM8K u otras pruebas.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de evaluación y de proceso de alineación documentado.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento del base, no se pueden caracterizar los sesgos.
- Longitud de contexto no especificada; no se debe asumir una ventana concreta en producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base (Orion y Kitchoon) antes de un uso comercial, ya que podrían imponer restricciones adicionales.
- El tamaño del repositorio (51,6 GB) y la falta de cuantizaciones oficiales complican el despliegue en hardware consumer sin trabajo previo de conversión.
- Comunidad muy reducida (41 descargas, 2 likes): no hay soporte, issues resueltos ni experiencia de uso documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Orion-Kitchoon-26B-A4B
- Modelo base Orion 26B A4B v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo base Kitchoon V2 26B A4B: https://huggingface.co/SubMaroon/Kitchoon-V2-26B-A4B
