# synergieloc/azoo-s03-GGUF

## Resumen

azo'o s03 es un modelo de generación de código derivado de Qwen2.5-Coder-7B-Instruct mediante la fusión de un adaptador LoRA propietario desarrollado por SynergieLoc. El resultado se distribuye exclusivamente como un archivo GGUF cuantizado en Q4_K_M de 4,68 GB (4.683.074.208 bytes), pensado para inferencia local en hardware de consumo. El modelo base es un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) publicado por Alibaba Cloud bajo licencia Apache 2.0.

El adaptador LoRA tiene rango 64, alpha 128 y se aplicó sobre todas las proyecciones lineales, con un entrenamiento declarado de 678 pasos repartidos en dos épocas. No se han publicado detalles sobre el dataset de ajuste, el proceso de alineación ni evaluaciones independientes de capacidades o seguridad. La model card indica explícitamente que las capacidades y límites deben verificarse en las tareas objetivo.

La relevancia de esta ficha es doble: por un lado, permite evaluar un ajuste fino de código sobre una base sólida y ampliamente conocida; por otro, su licencia personalizada (`synergieloc-azoo-s03-evaluation`) restringe el uso a evaluación técnica local no comercial, lo que condiciona cualquier despliegue en producción. Con solo 225 descargas y 2 likes en el momento de la consulta, se trata de una publicación de nicho con escasa validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | synergieloc-azoo-s03-evaluation (pesos fusionados); base Qwen bajo Apache 2.0 |
| Formato de pesos | GGUF (`azoo-s03-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso con atención por causalidad estándar y RoPE, sobre el que SynergieLoc aplicó un adaptador LoRA de rango 64 y alpha 128 en todas las proyecciones lineales. Posteriormente, los pesos fusionados se convirtieron a GGUF y se cuantizaron a Q4_K_M. El entrenamiento del adaptador se realizó en 678 pasos distribuidos en dos épocas, según las notas de entrenamiento publicadas.

No se especifica en la información disponible el volumen de tokens de entrenamiento del adaptador, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otra forma de alineación adicional sobre el ajuste. Tampoco se documentan innovaciones técnicas propias más allá de la fusión LoRA y la cuantización. El modelo base Qwen2.5-Coder-7B-Instruct incorpora por diseño capacidades de generación de código y soporte conversacional, pero las modificaciones introducidas por el adaptador no están descritas en detalle.

## Capacidades

- Generación de texto y código: el pipeline declarado es `text-generation` y los tags incluyen `code`, lo que sitúa el foco en tareas de programación.
- Conversación multi-turno: el tag `conversational` y la herencia de la variante Instruct indican soporte de diálogo.
- Razonamiento sobre código: al derivar de Qwen2.5-Coder, se espera capacidad para explicar, completar y refactorizar código, aunque no hay evaluación publicada que lo confirme para esta versión fusionada.
- Multilingüismo limitado: los idiomas declarados son inglés y francés; no se anuncia soporte de castellano ni de otros idiomas.
- Tool calling y function calling: no disponible en la información proporcionada para esta versión ajustada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es exclusivamente de texto.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Evaluación técnica local de ajustes de código: el modelo está pensado para probar el efecto del adaptador LoRA de SynergieLoc sobre Qwen2.5-Coder-7B-Instruct en un entorno controlado, sin fines comerciales, comparando la salida con la del modelo base.
- Asistencia de programación en IDE local: con un GGUF Q4_K_M de 4,68 GB, puede integrarse en editores o herramientas tipo myide para autocompletado y explicación de fragmentos de código en inglés o francés.
- Prototipado de agentes de código en estaciones de trabajo: permite experimentar con pipelines de generación y revisión de parches antes de decidir si se adopta una licencia comercial.
- Generación de tests unitarios y documentación técnica: tareas de texto sobre código donde la latencia local y la privacidad de los datos son prioritarias frente al rendimiento máximo.
- Traducción y adaptación de documentación técnica entre inglés y francés: dentro de los dos idiomas declarados, útil para equipos bilingües.
- Formación y demostraciones: al ser un GGUF ligero, sirve para talleres o charlas donde se quiera mostrar el flujo completo de fusión LoRA, conversión a GGUF y ejecución con Ollama.
- Investigación sobre cuantización: comparar el impacto de Q4_K_M frente a los pesos originales del modelo base en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe ningún benchmark público independiente ni evaluación de seguridad reproducida de forma independiente para esta versión fusionada y cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4,68 GB; en la práctica se necesitan aproximadamente 5-6 GB de VRAM para cargar pesos y overhead, y más según la longitud de contexto.
- GPU recomendadas: tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para ejecución completa en GPU; A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más, aunque la model card advierte que el tamaño del archivo no garantiza por sí solo una ejecución íntegra en VRAM en una tarjeta de 8 GB.
- Opciones de despliegue: Ollama (documentado en la model card con un `Modelfile`), llama.cpp y servidores compatibles con GGUF; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto, tal como señala el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| synergieloc/azoo-s03-GGUF | 7,6 B | No disponible | GGUF Q4_K_M | synergieloc-azoo-s03-evaluation (no comercial) | Ajuste LoRA propietario sobre Qwen2.5-Coder-7B-Instruct |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6 B | No disponible en esta ficha | Safetensors, GGUF oficiales | Apache 2.0 | Modelo base; uso comercial permitido |
| Otros derivados de Qwen2.5-Coder-7B | 7,6 B | Variable | GGUF, safetensors | Variable (Apache 2.0 en la mayoria) | Ecosistema amplio de fine-tunes con licencias permisivas |

La comparativa se limita a la información disponible. No se dispone de datos de rendimiento comparado entre azo'o s03 y el modelo base, por lo que la elección entre ambos debe basarse en la licencia y en pruebas propias sobre las tareas objetivo.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos fusionados se publican solo para evaluación técnica local no comercial; la inferencia comercial alojada, la redistribución de los pesos y los servicios alojados competidores requieren una licencia separada de SynergieLoc.
- Ausencia de benchmarks: no hay evaluaciones independientes de capacidades ni de seguridad, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar código o explicaciones plausibles pero incorrectas; la model card recomienda revisar el código generado y las respuestas con consecuencias prácticas.
- Sesgos: no se documentan análisis de sesgo; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento, no descritos en esta ficha.
- Cobertura idiomática limitada: solo inglés y francés declarados; el rendimiento en castellano no está garantizado.
- Contexto no especificado: la longitud de contexto efectiva de esta versión no se indica en la información disponible.
- Cuantización Q4_K_M: introduce pérdida de precisión respecto a los pesos originales; el impacto en tareas de código no ha sido evaluado públicamente.
- Escasa validación comunitaria: 225 descargas y 2 likes en el momento de la consulta, lo que reduce la confianza en su robustez en producción.
- Atribución obligatoria: deben conservarse `LICENSE-Qwen` y `NOTICE` por la base Apache 2.0 de Qwen.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/synergieloc/azoo-s03-GGUF)
- [Modelo base Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
- [SynergieLoc](https://synergieloc.fr)
- [myide — agente IA](https://myide.tech)
