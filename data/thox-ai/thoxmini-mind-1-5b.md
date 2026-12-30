# Thox-ai/ThoxMini-Mind-1.5B

## Resumen

ThoxMini-Mind-1.5B es un paquete de configuracion publicado por Thox-ai sobre los pesos de Qwen/Qwen2.5-1.5B-Instruct, orientado a inferencia local mediante Ollama. No se trata de un modelo entrenado por THOX: el repositorio contiene unicamente el empaquetado (un `Modelfile` de Ollama, un manifiesto de release y un knowledge pack en JSONL con 8 entradas publicas verificadas), mientras que los pesos reales son los del modelo base de Qwen, descargados por Ollama a partir de un digest fijado en el manifiesto.

El objetivo declarado es el soporte a la toma de decisiones en dispositivo ("on-device decision support") dentro de la configuracion objetivo ThoxMini de 12 GB, con un perfil de sistema propio y recuperacion anclada al knowledge pack v0.1. El modelo tiene 1.5B de parametros, licencia Apache-2.0 heredada del base y ventana de contexto de 8.192 tokens segun la evaluacion publicada.

Es relevante ahora principalmente como ejemplo de un patron de distribucion "local-first" basado en configuracion en lugar de fine-tuning, y como advertencia sobre repositorios retirados: la propia model card indica que este repositorio es una copia retirada y que el modelo activo es Thox-ai/ThoxIOS-Edge-1.5B (Ollama: `thox-ai/thox-ios-edge-1.5b`). El repositorio de Hugging Face no contiene pesos (tamano 0.0 GB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; sin cambios por parte de THOX) |
| Parametros totales | 1.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (segun la seccion de evaluacion de la model card) |
| Tipos de cuantizacion | No disponible (la model card menciona "Q4-class" como referencia de encaje en hardware; el tag de Ollama `qwen2.5:1.5b` se fija por digest) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Ollama Modelfile en el repositorio; los pesos se obtienen del base fijado en `manifest.json` (digest `65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b`) |

## Arquitectura y entrenamiento

THOX no ha entrenado estos pesos. La arquitectura es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B de parametros con soporte de chat instruct. La personalizacion consiste en un perfil de sistema incluido en el `Modelfile` y un knowledge pack versionado (`thox-knowledge-v0.1.jsonl`, 4.652 bytes, 8 entradas publicas verificadas) pensado para respuestas ancladas en recuperacion.

La model card documenta una iteracion del perfil: tras el primer build, el perfil se reforzo con una regla explicita de "estado en vivo" colocada al inicio del perfil y una frase de cierre sobre ausencia de telemetria en vivo, y solo se publico el build reforzado (pass 2). No se mencionan RLHF, DPO ni datos de entrenamiento propios mas alla del contenido del knowledge pack.

## Capacidades

- Generacion de texto en ingles mediante el pipeline `text-generation`.
- Soporte a decisiones en dispositivo ("on-device decision support") con respuestas ancladas al knowledge pack v0.1 cuando se le suministra el pasaje correspondiente.
- Comportamiento conversacional instruct heredado de Qwen2.5-1.5B-Instruct (multi-turno basico).
- Rechazo de confirmaciones sobre topologia fabricada (trampa de topologia superada en la evaluacion del autor).
- Respuestas de enrutamiento emitidas como recomendacion etiquetada ("local first, cloud only with explicit consent"), no como afirmacion de estado en vivo.
- Ejecucion offline y standalone; el runtime opcional de THOX anade descubrimiento MeshStack y ejecucion autorizada.
- No dispone de vision, audio ni modo de razonamiento explicito (no disponible en la informacion proporcionada).

## Casos de uso

- Asistente local offline en portatil o escritorio: mediante `ollama run Thox-ai/thox-ios-edge-1.5b` se obtiene un endpoint local de chat para consultas de perfil general. Encaja porque el footprint medido en carga es de 1.37 GB de RAM en CPU, sin VRAM.
- Soporte a decisiones en dispositivo con contexto acotado: preguntas breves con un pasaje del knowledge pack suministrado en el prompt. El autor midio 7/8 temas respondidos con los hechos del pack cuando se aporta el pasaje.
- Base para prototipos de agentes con recuperacion: el modelo responde como recomendacion etiquetada y el runtime opcional de THOX anade enrutamiento MeshStack y autorizacion de ejecucion; util para validar arquitecturas de orquestacion antes de invertir en modelos mayores.
- Pruebas de evaluacion de "trampas" de contexto: el comportamiento medido frente a la trampa de topologia fabricada lo hace util como sujeto de baterias de prueba sobre alucinacion y adherencia al perfil de sistema en modelos pequenos.
- Integracion en pipelines de CI con presupuesto minimo: 11.35 tok/s en generacion larga (1.024 tokens) sobre un host x86_64 de 4 vCPU y 8 GB RAM, suficiente para pruebas de humo (3/3 preguntas de humo respondidas de forma coherente segun el autor) sin GPU.
- Demostracion reproducible de despliegue basado en configuracion: descargar el repositorio de Hugging Face y ejecutar `ollama create` con el `Modelfile` permite reproducir exactamente el paquete, incluido el digest del base y la version del knowledge pack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta mediciones internas de 2026-10-31 en un host CPU x86_64 (4 vCPU / 8 GB), con contexto de 8.192 tokens:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de texto largo | 11,35 tok/s | bench de 1.024 tokens |
| Respuestas cortas | 12,9-29,5 tok/s | set de smoke tests |
| Memoria en carga | 1,37 GB RAM / 0 GB VRAM | ejecucion en CPU |
| Preguntas de humo | 3/3 coherentes y en perfil | set de fabrica |
| Anclaje al Knowledge Pack v0.1 | 7/8 temas con hechos del pack | con pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | Rechazada | prueba de adherencia al perfil |
| Pregunta de enrutamiento | Recomendacion etiquetada | local primero, nube con consentimiento |

## Requisitos de hardware

- VRAM estimada: 0 GB en el caso medido (ejecucion completamente en CPU); el modelo en si es de 1.5B y el autor lo describe como apto para hardware que aguante un modelo de clase Q4.
- Memoria medida en carga: 1,37 GB de RAM con el build evaluado sobre host x86_64 de 4 vCPU / 8 GB.
- GPU: no disponible como recomendacion especifica en la model card; el perfil publicado es "local-first" y la evaluacion se hizo en CPU.
- Cabe en GPU consumer: el tamano (1.5B) es compatible con GPUs consumer en cuantizaciones de 4 bits, aunque no hay datos de VRAM ni de throughput en GPU publicados por el autor.
- Despliegue: Ollama es la via principal (`Modelfile`, `ollama create`, `ollama run`). El runtime opcional de THOX anade descubrimiento MeshStack y ejecucion autorizada. No se mencionan vLLM, TGI ni llama.cpp en la informacion proporcionada.
- Latencia y throughput estimados: 11,35 tok/s en generacion larga y 12,9-29,5 tok/s en respuestas cortas, ambos en CPU.
- Estado de cualificacion: el autor indica explicitamente que es una configuracion objetivo y que "no esta cualificada en hardware de dispositivo".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base / entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|
| ThoxMini-Mind-1.5B | 1.5B | 8.192 tokens (segun evaluacion del autor) | Qwen2.5-1.5B-Instruct, sin entrenamiento adicional | Apache-2.0 | Retirado; sustituido por ThoxIOS-Edge-1.5B |
| Thox-ai/ThoxIOS-Edge-1.5B | 1.5B (heredados) | No disponible | Mismos pesos que este repositorio, segun el aviso de retiro | Apache-2.0 (no confirmado en la informacion disponible) | Activo en Ollama como `thox-ai/thox-ios-edge-1.5b` |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible en la informacion proporcionada | Modelo base de Qwen | Apache-2.0 (heredada) | Activo |

Los tres elementos comparten los mismos pesos subyacentes; la diferencia entre el primer y el segundo es de nomenclatura y empaquetado, no de arquitectura ni de rendimiento. No hay datos de benchmarks comparativos entre ellos en la informacion disponible.

## Limitaciones y advertencias

- Repositorio retirado: la model card indica que es una "retired copy" que no recibira actualizaciones y que el modelo vivo es Thox-ai/ThoxIOS-Edge-1.5B. Cualquier integracion nueva deberia apuntar al reemplazo.
- No contiene pesos: el repositorio Hugging Face solo incluye `Modelfile`, `manifest.json` y `thox-knowledge-v0.1.jsonl` (tamano total 0.0 GB). Requiere descargar el base desde Ollama.
- Modelo pequeno: con 1.5B de parametros el razonamiento y la recuperacion de conocimiento son materialmente limitados; la propia model card lo advierte y pide tratar sus respuestas en consecuencia.
- Anclaje parcial: la evaluacion de grounding con el knowledge pack dio 7/8 temas correctos incluso con el pasaje suministrado, de modo que el fallo residual es del 12,5 % en ese conjunto.
- Sin contexto suministrado, el modelo debe declinar en lugar de inventar especificaciones de THOX; el comportamiento depende del perfil de sistema y no de entrenamiento especifico.
- Comportamiento de rechazo: es el del modelo base, moderado solo por el perfil de sistema; el autor aclara que no se comercializa como "uncensored".
- Solo ingles: el tag de idioma es `en` y no se documentan otros idiomas.
- No cualificado en hardware de dispositivo: la publicacion es una configuracion objetivo sin validacion de dispositivo.
- Las acciones externas requieren autorizacion del runtime; los pesos por si solos nunca proporcionan enrutamiento en vivo ni acceso a malla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Mind-1.5B
- Modelo sustituto en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Edge-1.5B
- Modelo sustituto en Ollama: https://ollama.com/thox-ai/thox-ios-edge-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Página del proyecto y del modelo en Hugging Face: no disponible
- Paper, blog y demo: no disponibles en la informacion proporcionada
