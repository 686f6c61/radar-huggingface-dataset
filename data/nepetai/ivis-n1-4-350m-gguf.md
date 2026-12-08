# nepetai/Ivis-N1.4-350M-GGUF

## Resumen

Ivis-N1.4-350M es un modelo de lenguaje ultraligero de tipo edge, desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudí) en colaboración con Qissat Najah. Pertenece a la familia Ivis-N1.4, que combina una arquitectura híbrida Mamba-2, Transformer con atención GQA y un MoE disperso. El modelo está especializado en diseño web profesional (HTML5, Tailwind CSS, React, Node.js, SQL) y en gestión de tiendas de comercio electrónico mediante llamadas a herramientas estructuradas en JSON.

Con 340 millones de parámetros reales (354M según la model card) y una ventana de contexto de 128K tokens, el modelo se distribuye como GGUF en cuantización Q8_0 con un tamaño de fichero de 349 MB. Está pensado como una vista previa experimental para investigación y pruebas en entornos con poca memoria, y el propio autor recomienda usar las variantes mayores (1.5B, 3B o 7B-A1B) para tareas de producción en árabe, web y comercio.

La licencia es Apache 2.0 y deriva del modelo ibm-granite/granite-4.0-h-350m, lo que lo hace interesante para despliegues en CPU, dispositivos de borde y prototipado rápido de agentes conversacionales con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer (GQA) + MoE disperso |
| Parametros totales | 340.332.224 (354M según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q8_0 (GGUF casi sin pérdida) |
| Idiomas soportados | ar, en, fr, es, de |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es híbrida: combina capas Mamba-2 (modelo de espacio de estados) con capas Transformer que usan atención de consultas agrupadas (GQA) y un mezclador de expertos (MoE) disperso. Esta combinación busca alto rendimiento en contextos largos con coste computacional reducido, algo crítico en un modelo de 350M pensado para CPU y dispositivos de borde. El modelo deriva de ibm-granite/granite-4.0-h-350m, del que hereda la base arquitectónica y la licencia Apache 2.0.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card menciona especialización en HTML5, Tailwind CSS, React, Node.js, SQL y en gestión de tiendas de comercio electrónico con tool calls en JSON, pero no detalla el proceso de ajuste ni los datos empleados. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del propio diseño híbrido.

## Capacidades

- Generación de texto conversacional multi-turno en árabe, inglés, francés, español y alemán.
- Generación de código para desarrollo web: HTML5, Tailwind CSS, React, Node.js y consultas SQL.
- Llamadas a herramientas estructuradas en JSON mediante etiquetas tool_call, orientadas a la gestión de tiendas de comercio electrónico.
- Comportamiento de agente con razonamiento multi-paso, según los tags de la model card (agent, ecommerce, web-design).
- Soporte de contexto largo de hasta 128K tokens, útil para conversaciones extensas o documentos grandes.
- Compatibilidad con endpoints y despliegue ligero (endpoints_compatible, ollama, llama.cpp).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistente de diseño web en el borde: el modelo puede generar maquetas HTML5 con Tailwind CSS y componentes React directamente en un portátil o en un servidor sin GPU, gracias a su tamaño de 349 MB y su despliegue vía Ollama o llama.cpp.
- Gestión de tienda de comercio electrónico: emite tool calls en JSON para consultar stock, crear pedidos o actualizar precios, integrándose en un backend Node.js con base de datos SQL.
- Prototipado rápido de agentes conversacionales: permite validar flujos de razonamiento multi-paso y tool calling en un entorno de investigación antes de migrar a las variantes 1.5B, 3B o 7B-A1B.
- Atención al cliente multilingüe de bajo coste: cubre conversaciones multi-turno en cinco idiomas con contexto de 128K tokens, adecuado para soporte en dispositivos con memoria limitada.
- Generación de consultas SQL asistida: traduce peticiones en lenguaje natural a consultas SQL para paneles de administración de tiendas, con validación humana en producción.
- Pruebas de regresión en CI/CD: al ser un GGUF de 349 MB, puede ejecutarse en runners modestos para verificar que las plantillas de código web generadas cumplen los contratos esperados.
- Educación y demos offline: despliegue en entornos sin conectividad o con hardware muy limitado para mostrar conceptos de agentes y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (fichero de 349 MB más overhead de contexto); con contexto de 128K la memoria KV crece de forma notable, por lo que conviene limitar `-c` a valores prácticos (por ejemplo, 8192 tokens como en el ejemplo de la model card).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde y Raspberry Pi con suficiente RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/nepetai/Ivis-N1.4-350M-GGUF`), llama.cpp (`llama-server -m Ivis-N1.4-350M-Q8_0.gguf --port 8080 -c 8192`), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card afirma "high throughput on simple CPUs" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ivis-N1.4-350M | 340M (354M según card) | 128K | Apache 2.0 | GGUF Q8_0 | Híbrido Mamba-2 + Transformer + MoE, especializado en web y e-commerce |
| ibm-granite/granite-4.0-h-350m | 350M | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva Ivis; sin especialización declarada en web/e-commerce |
| Ivis-N1.4-1.5B | 1.5B | no disponible | Apache 2.0 | no disponible | Variante mayor de la misma familia, recomendada por el autor para producción |

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "Experimental Edge Preview" y recomienda las variantes 1.5B, 3B o 7B-A1B para producción.
- Riesgo de alucinación elevado por su tamaño reducido (340M), especialmente en tareas de razonamiento complejo, SQL avanzado o generación de código extenso.
- Cobertura multilingüe declarada (ar, en, fr, es, de) pero sin evaluación publicada de calidad por idioma; el árabe es el foco declarado del autor.
- Ventana de 128K tokens nominal, pero el ejemplo de despliegue usa `-c 8192`; el rendimiento real en contextos muy largos no está documentado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al derivar de granite-4.0-h-350m, hereda los sesgos de su modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un preview experimental conviene validar exhaustivamente antes de integrarlo en flujos productivos.
- El repositorio tiene pocas descargas (252) y cero likes, lo que limita la evidencia comunitaria sobre su comportamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-350M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843
