# suii0x/sair-modular-v2

## Resumen

SAIR-Modular v2 (nombre interno `HexModDecoder`) es una red neuronal independiente desarrollada por el usuario suii0x para resolver el SAIR Foundation Modular Arithmetic Challenge. El modelo calcula directamente la operación `(a * b) mod p` a partir de los operandos en bruto `(a, b, p)`, cubriendo los niveles 1 a 4 del desafío. No es un modelo de lenguaje generalista: es un modelo especializado en aritmética modular entrenado desde cero.

La arquitectura se describe como un transformer con implementación en PyTorch, entrenado de forma "clean-room" (sin reutilizar código ni pesos de terceros). El autor reconoce la influencia de MCSC (`MAC01-T00008`, repositorio `MCarreira/recurrent-raw`) como demostración previa de que una arquitectura de tipo scratchpad autorregresiva de un solo modelo puede cumplir el estándar de cumplimiento de la competición, pero afirma que todo el código y los pesos de la versión 2 se escribieron y entrenaron de forma independiente.

El modelo tiene un interés limitado fuera del ámbito de la competición: el repositorio ocupa 0,0 GB, no registra descargas ni interacciones, no declara idiomas soportados y no publica resultados de benchmarks en la información disponible. Es relevante únicamente como referencia de investigación en tareas sintéticas de aritmética modular y como ejemplo de arquitectura scratchpad autorregresiva aplicada a un problema algorítmico acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (scratchpad autorregresivo, según la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea aritmética, no lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (entrenado en PyTorch) |

## Arquitectura y entrenamiento

La model card describe una red neuronal de extremo a extremo basada en transformer, implementada en PyTorch, que resuelve la multiplicación modular `(a * b) mod p` directamente a partir de los operandos sin módulos externos de cálculo simbólico. La referencia a MCSC sugiere que el diseño sigue un esquema de scratchpad autorregresivo: el modelo genera pasos intermedios antes de emitir el resultado final, lo que permite cumplir el estándar de cumplimiento estricto de la competición.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas más allá del propio enfoque scratchpad. El autor indica que los registros de ablaciones y resultados están en `experiments/README.md` dentro del repositorio, y que el desarrollo contó con asistencia de "Gemini 4 Neon" para el diseño de arquitectura, la implementación, los scripts de entrenamiento y la documentación.

## Capacidades

- Cálculo de multiplicación modular `(a * b) mod p` a partir de operandos en bruto, en los niveles 1 a 4 del SAIR Foundation Modular Arithmetic Challenge.
- Razonamiento algorítmico mediante scratchpad autorregresivo (generación de pasos intermedios antes del resultado).
- Ejecución en PyTorch sobre CPU o GPU, según la implementación del autor.
- No se documentan capacidades de tool calling, function calling, agentes, multilingüismo, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte de conversación ni generación de texto libre.

## Casos de uso

- Evaluación de arquitecturas scratchpad en tareas aritméticas sintéticas: el modelo sirve como referencia para estudiar si un transformer autorregresivo puede aprender multiplicación modular sin cálculo simbólico auxiliar.
- Reproducción de experimentos del SAIR Foundation Modular Arithmetic Challenge: permite comparar el enfoque clean-room del autor con la implementación de referencia MCSC en los niveles 1 a 4.
- Investigación en generalización algorítmica: útil para analizar cómo se comporta un transformer entrenado desde cero en un dominio con estructura algebraica bien definida y verificable.
- Docencia en aprendizaje automático: ejemplo acotado de entrenamiento de un transformer en PyTorch sobre una tarea con métrica objetiva y sin ambigüedad.
- Pruebas de infraestructura de entrenamiento e inferencia: al ser un modelo pequeño y de propósito único, sirve para validar pipelines de PyTorch antes de escalar a modelos mayores.
- Estudio de cumplimiento de reglas de competición: el modelo documenta explícitamente el estándar de compliance y la separación respecto a implementaciones previas, lo que resulta útil para diseñar entornos de evaluación con restricciones estrictas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `experiments/README.md` para los registros de ablaciones y resultados, pero dichos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros totales ni tamaño de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un modelo de tamaño reducido, pero no se confirma.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor indica implementación en PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAIR-Modular v2 (`HexModDecoder`) | no disponible | no disponible | `(a * b) mod p`, niveles 1-4 | Apache 2.0 | Hugging Face (0 descargas) |
| MCSC (`MAC01-T00008`, `MCarreira/recurrent-raw`) | no disponible | no disponible | Aritmética modular con scratchpad | no disponible | Repositorio referenciado por el autor |
| Alternativas generalistas (p. ej. modelos de código) | variable | variable | Aritmética y razonamiento general | variable | Amplia |

No se dispone de datos de rendimiento comparables entre SAIR-Modular v2 y MCSC en la información proporcionada. Los modelos de lenguaje generalistas podrían resolver la misma tarea, pero no se han publicado comparaciones directas en el material disponible.

## Limitaciones y advertencias

- Modelo de propósito único: no es un modelo de lenguaje; no genera texto libre, no conversa y no soporta tool calling.
- Sin datos publicados de benchmarks, parámetros, contexto ni composición del dataset: la evaluación independiente es imposible con la información disponible.
- Sin descargas ni interacciones registradas: no hay evidencia de uso comunitario ni de validación externa.
- Idiomas no declarados: la tarea es aritmética, por lo que el multilingüismo no aplica, pero conviene no asumir capacidades lingüísticas.
- Riesgo de sobreajuste a los niveles 1-4 del desafío: no se documenta generalización a otros rangos de operandos o módulos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos publicados en el repositorio (0,0 GB) impide verificar su disponibilidad real.
- La model card menciona asistencia de "Gemini 4 Neon" en el desarrollo; conviene revisar el repositorio para auditar la procedencia del código y los pesos.
- No se documentan sesgos, pero al ser un modelo aritmético entrenado desde cero, su comportamiento fuera del dominio de entrenamiento es impredecible.

## Enlaces

- Hugging Face: https://huggingface.co/suii0x/sair-modular-v2
- Repositorio de referencia MCSC: `MCarreira/recurrent-raw`, commit `f9a757ab5c52d12f0beb6fc76b43a9ff326f327f` (referenciado en la model card)
- Registros de experimentos: `experiments/README.md` (referenciado en la model card, no enlazado directamente)
