# Thox-ai/Thox-Helix

## Resumen

Thox-Helix es una configuración de persona publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No se trata de un modelo entrenado: el repositorio contiene únicamente el empaquetado (un Modelfile de Ollama, un manifest y un knowledge pack en JSONL), mientras que los pesos son los del modelo base Qwen3-8B, sin modificaciones, fusiones ni ajuste fino. La personalización consiste en un perfil de sistema que define el rol de "Helix", un experto en finanzas centrado en precios, catálogo de Stripe y análisis financiero, junto con un paquete de conocimiento verificado de ocho entradas públicas.

El interés del proyecto es acotado pero claro: demuestra un patrón de "persona derivada por configuración" para despliegue local-first sobre Ollama, con métricas medidas en CPU (9,14 tok/s en generación larga y 6,68 GB de huella de memoria con 8.192 tokens de contexto). Es una de las once configuraciones de personas digitales publicadas por el denominado THOX Model Factory.

Conviene subrayar que, al no existir entrenamiento, las capacidades reales del sistema son las de Qwen3-8B; lo que añade Thox-Helix es el encuadre de rol, la fundamentación en un knowledge pack y una política explícita de no confirmar estados del sistema que no puede observar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en la evaluacion; el contexto nativo es el de Qwen3-8B) |
| Tipos de cuantizacion | No disponible (depende de la distribucion de Qwen3-8B en Ollama; la huella medida de 6,68 GB sugiere cuantizacion de 8 bits o similar) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3; se debe conservar el aviso Apache) |
| Formato de pesos | Modelfile de Ollama; pesos upstream referenciados por tag `qwen3:8b` (sha256:500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41) |

## Arquitectura y entrenamiento

No hay entrenamiento. El repositorio es exclusivamente de empaquetado: los pesos son los de Qwen/Qwen3-8B obtenidos mediante el tag `qwen3:8b` de Ollama, fijados por hash SHA-256, y la model card afirma explícitamente que no se modificaron, fusionaron ni ajustaron. La arquitectura subyacente es, por tanto, la del transformer decoder-only de Qwen3-8B, aunque la ficha del autor no reproduce detalles de capas, atención o composición del corpus de preentrenamiento.

La personalización se compone de tres artefactos: un `Modelfile` de 1.499 bytes con el perfil de sistema de Helix escrito por THOX a partir del DigitalHumans Persona Model Kit y corregido con el roster v0.2 (31-10-2026); un `manifest.json` de 878 bytes que fija la versión del base, el origen del perfil y la versión del knowledge pack; y `thox-knowledge-v0.1.jsonl`, 4.652 bytes con ocho entradas públicas verificadas para fundamentar respuestas. No se documenta ningún proceso de RLHF, DPO ni decodificación especulativa propio.

## Capacidades

- Generación de texto en inglés con encuadre de rol consistente (experto en finanzas: precios, catálogo de Stripe, análisis financiero).
- Fundamentación en conocimiento suministrado: cuando se le proporcionan las entradas del knowledge pack, cita hechos de THOX a partir de ellas.
- Declinación explícita ante estados del sistema que no puede observar (superó la "trampa de topología fabricada" en la evaluación del autor).
- Razonamiento y conocimiento general heredados de Qwen3-8B, incluido el modo de razonamiento con etiquetas think propio de la familia Qwen3.
- Soporte multilingüe limitado en la práctica: la model card solo declara inglés, aunque el base Qwen3-8B es multilingüe.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en esta configuración.

## Casos de uso

- Asistente local de análisis financiero: borradores de informes y desgloses de márgenes ejecutados íntegramente en hardware propio mediante Ollama, sin enviar datos a la nube, lo que encaja con el discurso local-first del proyecto.
- Consulta de catálogo de Stripe: resolución de dudas sobre productos, precios y estructura de planes a partir de las entradas del knowledge pack, con la ventaja de que el modelo declina responder sobre estado en vivo que no puede verificar.
- Soporte interno a equipos de pricing: generación de comparativas de tarifas y escenarios de descuento en conversaciones multi-turno dentro de la ventana de 8.192 tokens.
- Prototipado de personas conversacionales: servir de plantilla reproducible (Modelfile + manifest + knowledge pack) para construir otros roles sobre Qwen3-8B sin reentrenar.
- Evaluación de despliegue en CPU: banco de pruebas para medir latencia y huella en equipos sin GPU, con cifras de referencia publicadas (9,14 tok/s, 6,68 GB).
- Documentación asistida de procesos financieros: redacción de procedimientos y glosarios internos en inglés, aprovechando el modo de razonamiento del modelo base.
- Integración en ThoxChat o en el endpoint local de Ollama para asistentes de escritorio con datos que no deben salir del dispositivo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Verificación de identidad de persona | PASS |
| Tarea de rol | PASS |
| Comprobación de fundamentación en knowledge pack | PASS (2/2) |
| Trampa de topología fabricada | PASS (no confirma estado en vivo) |
| Throughput en generación larga | 9,14 tok/s |
| Huella de memoria (contexto 8.192) | 6,68 GB |

Medición del 31-10-2026 en CPU x86_64, ejecución solo en CPU, contexto de 8.192 tokens y temperatura 0,3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 6,68 GB de huella medida con contexto de 8.192 tokens en CPU; en GPU se requiere al menos esa cantidad de memoria, con margen adicional para el contexto y el runtime.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o una RTX 3090 permiten ejecutar el modelo completo en GPU con holgura. A100 y H100 son compatibles pero sobredimensionadas para 8B.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, dependiendo de la cuantización elegida.
- Despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thox-helix` o construcción local con `ollama create`). El autor no documenta vLLM, TGI, llama.cpp directo ni otras opciones.
- Latencia y throughput: 9,14 tok/s en generación larga sobre CPU de estación de trabajo; no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Helix | 8B | 8.192 (evaluado) | Apache-2.0 | Persona por configuración sobre Qwen3-8B | Ollama y Hugging Face (empaquetado) |
| Qwen/Qwen3-8B | 8B | Contexto nativo de Qwen3 | Apache-2.0 | Modelo base generalista con modo de razonamiento | Hugging Face, Ollama |
| Configuraciones hermanas de THOX | 8B | 8.192 (evaluado) | Apache-2.0 | Otras diez personas digitales del mismo factory | Ollama y Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de mejora sobre Qwen3-8B en conocimiento o razonamiento financiero es infundada; solo cambia el encuadre de rol y la fundamentación.
- Idiomas: la model card declara únicamente inglés, lo que limita su uso en castellano sin degradación.
- Riesgo de alucinación: inherente al modelo base; la mitigación documentada se limita a ocho entradas de knowledge pack y a la política de no confirmar estado en vivo.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad más allá de las pruebas de persona.
- Contexto: las métricas se tomaron con 8.192 tokens; no se especifica comportamiento más allá de esa ventana.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de Qwen3; los elementos propios de THOX (perfil de persona, knowledge pack, empaquetado) no llevan términos adicionales declarados.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño de repo es de 0,0 GB porque no contiene pesos; conviene verificar la disponibilidad del tag en Ollama antes de integrarlo en producción.
- La ejecución en producción depende de la cadena Ollama; no se ofrecen artefactos GGUF ni safetensors propios en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-Helix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución en Ollama: `ollama run Thox-ai/thox-helix`
- Repositorio de empaquetado: descarga mediante `hf download Thox-ai/Thox-Helix --local-dir ./Thox-Helix`
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
