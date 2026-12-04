# openamer-max/openamer-max-tab

## Resumen

OpenAmer-Tab es un ajuste fino (LoRA) del modelo Qwen2.5-7B-Instruct, desarrollado por openamer-max como tercer escalafón de la familia OpenAmer, una serie de modelos organizados por el hardware objetivo (reloj, teléfono, tableta, escritorio, estación de trabajo). Este escalafón apunta a tabletas y equipos de gama media, con un total de 7.615.616.512 parámetros y un contexto declarado de 16k tokens. Se distribuye principalmente como GGUF Q4_K_M de 4,4 GB para su uso con llama.cpp y Ollama.

El modelo está especializado en un asistente de producto: responde con precisión sobre las características de OpenAmer, rechaza honestamente cuando la respuesta no está en el contexto y mantiene la polaridad correcta en negaciones. Está afinado para alemán y bosnio (con croata y serbio en las etiquetas), además del inglés, y conserva las capacidades generales del Qwen2.5-7B subyacente para documentos, código y aritmética básica.

Su relevancia actual radica en el despliegue local sin nube ni claves de API: el autor publica un ejecutable de Windows que integra el modelo vía Ollama, y ofrece pesos en formato GGUF listos para consumir con un solo comando. La licencia Apache-2.0 facilita la integración comercial, aunque el modelo está claramente orientado a un caso de uso vertical (el ecosistema OpenAmer) más que a un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct con adaptador LoRA) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16k tokens (declarado en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4,4 GB); f16 (14,5 GB) |
| Idiomas soportados | de, bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7,62B parámetros con atención por ventanas deslizantes y RoPE, y se ajusta mediante un adaptador LoRA (según las etiquetas del repositorio). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO adicionales sobre el ajuste supervisado.

La innovación principal no es arquitectónica sino de producto: el autor organiza la familia por hardware objetivo y publica un "banco de pruebas congelado" de 45 casos (y anteriormente uno de 23) para comparar todas las variantes con el mismo conjunto. El modelo se distribuye cuantizado en Q4_K_M para reducir la huella a 4,4 GB y permitir inferencia en CPU con latencias declaradas de 0,2 a 1,1 segundos.

## Capacidades

- Generación de texto conversacional en alemán, bosnio, croata, serbio e inglés.
- Respuesta a preguntas de producto con rechazo honesto cuando el dato no está en el contexto.
- Manejo correcto de la polaridad de negaciones en respuestas.
- Procesamiento de documentos (Word, Excel, PDF) y resumen de textos largos gracias al contexto de 16k.
- Generación de código y aritmética básica heredadas del Qwen2.5-7B base.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-7B-Instruct.
- Capacidad de razonamiento multi-paso limitada; el autor advierte que las cadenas largas de razonamiento son frágiles.
- No incluye visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistente de producto offline: responde preguntas frecuentes sobre OpenAmer con datos verificados y rechaza cuando no sabe, adecuado para atención al usuario sin conexión.
- Despliegue en tableta o portátil de gama media: con 4,4 GB en Q4_K_M y unos 6 GB de RAM, cabe en dispositivos con recursos limitados y funciona en CPU.
- Atención al cliente multilingüe en Balcanes y Europa central: cubre alemán, bosnio, croata, serbio e inglés en una sola ventana de contexto de 16k para conversaciones multi-turno.
- Resumen y extracción de documentos: procesa PDF, Word y Excel en local para equipos que no pueden enviar datos a la nube.
- Generación de código asistida en entornos aislados: integrable en pipelines locales mediante tool calling, sin dependencia de API externa.
- Prototipado de agentes locales: el autor lo integra en el agente OpenAmer con 126 herramientas, control de navegador y entrada de voz, útil para validar flujos de agente en escritorio.
- Traducción y adaptación de contenido entre alemán y lenguas eslavas del sur: aunque el autor remite a su API de traducción para cobertura completa de 138 idiomas, el modelo cubre los pares principales.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Banco congelado de 45 casos (producto) | 42/45 (93,3 %) |
| Banco congelado de 23 casos no vistos | 22/23 (95,7 %) |
| Categorías del banco de 23 | hechos 7/7 · paráfrasis 3/3 · rechazos 5/5 · bosnio 2/3 · rechazos en bosnio 1/1 · largo 1/1 · corto 1/1 · borde 2/2 |
| Prueba fresca de 12 preguntas nunca vistas | 12/12 (verificado por contenido) |
| Latencia | 0,2 – 1,1 s en CPU |
| Tamaño | 4,7 GB en Ollama (Q4_K_M), 14,5 GB en f16 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 6 GB de RAM para la variante Q4_K_M (4,4 GB de pesos); 14,5 GB para f16.
- GPU recomendadas: no disponibles en la información; el modelo está optimizado para CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para Q4_K_M (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); también en CPU.
- Opciones de despliegue: Ollama (`ollama run amersacirovic/openamer-max-tab`), llama.cpp, y cualquier runtime compatible con GGUF.
- Latencia y throughput: 0,2–1,1 s por respuesta en CPU según el autor; throughput no disponible.
- El autor publica una tabla de compatibilidad por dispositivo en su página de "Gerätepass", con RAM y tamaño por modelo de la familia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| OpenAmer-Tab | 7,62B | 16k | Apache-2.0 | Asistente de producto, alemán/bosnio, local |
| Qwen2.5-7B-Instruct (base) | 7,62B | 32k (según el modelo original) | Apache-2.0 | Asistente generalista multilingüe |
| OpenAmer-Phone | 3,09B | no disponible | Apache-2.0 | Asistente de producto para smartphone |
| OpenAmer-Desktop | 14,7B | no disponible | Apache-2.0 | Asistente de producto para escritorio |

La comparación con el Qwen2.5-7B-Instruct original muestra que OpenAmer-Tab reduce el contexto efectivo a 16k y especializa el comportamiento en un dominio concreto, a cambio de perder generalidad. Frente a las otras variantes de la familia, el escalafón Tab ocupa el punto medio entre Phone y Desktop. No se dispone de datos de benchmarks comparativos directos con otros modelos de 7B en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce una redacción débil en bosnio: responde correctamente en sustancia pero no emplea los términos "internet" o "mreža" en una de las preguntas del banco.
- No garantiza multiplicaciones de cuatro dígitos; conviene verificar la aritmética antes de confiar en ella.
- No sustituye a un modelo grande: con 7,62B, las cadenas de razonamiento largas son frágiles.
- El contexto declarado es de 16k, inferior al de otros modelos de la misma familia (Qwen2.5-7B-Instruct original soporta 32k).
- Riesgo de alucinación inherente a los modelos de 7B, especialmente fuera del dominio de producto para el que fue ajustado.
- La model card incluye enlaces a un ejecutable de Windows y a una API de traducción externa; conviene verificar su procedencia antes de ejecutarlos en producción.
- La licencia Apache-2.0 permite uso comercial, pero el modelo está afinado para el ecosistema OpenAmer y su rendimiento fuera de ese dominio no está documentado.
- No se han publicado evaluaciones independientes de sesgos ni de robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openamer-max/openamer-max-tab
- Modelo en Ollama: https://ollama.com/amersacirovic/openamer-max-tab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Web del proyecto: https://openamer-max.github.io
- Código fuente: https://github.com/openamer-max/openamer
- Tabla de compatibilidad por dispositivo: https://openamer-max.github.io/geraetepass/
- Demo en el navegador: https://openamer-max-openamer-max-demo.hf.space
- API de traducción (138 idiomas): https://openamer-max-openamer-translate.hf.space/health
- Ejecutable de Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Modelo hermano (Phone): https://huggingface.co/openamer-max/openamer-max-phone
- Modelo hermano (Watch): https://huggingface.co/openamer-max/openamer-max-watch
