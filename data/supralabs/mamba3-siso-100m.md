# SupraLabs/Mamba3-SISO-100M

## Resumen

Mamba3-SISO-100M es un modelo publicado por SupraLabs en Hugging Face bajo acceso restringido (gated). Por el nombre del repositorio, se trata de una variante de arquitectura Mamba de tercera generacion (state space model, SSM) con un tamano nominal de 100 millones de parametros y una configuracion denominada SISO (single-input single-output, probablemente referida a su esquema de entrada/salida o a la variante de mezcla de estados). No obstante, la informacion disponible en la ficha de Hugging Face no incluye model card, pipeline, licencia ni idiomas declarados.

El dato mas llamativo es el tamano del repositorio: 45,3 GB para un modelo nominal de 100M de parametros. Esto sugiere que el repositorio contiene multiples checkpoints, pesos en precision completa, estados de entrenamiento (optimizador) o artefactos auxiliares, y no un unico conjunto de pesos de inferencia. Es relevante para desarrolladores e investigadores interesados en arquitecturas SSM eficientes en contexto largo, aunque la ausencia de documentacion y el acceso restringido limitan seriamente su evaluacion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (state space model, variante Mamba3 segun el nombre); detalles no disponibles |
| Parametros totales | 100M (segun el nombre del repositorio; no confirmado en model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 45,3 GB, lo que sugiere safetensors u otro formato binario, sin confirmar) |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura Mamba de tercera generacion. Los modelos Mamba son state space models con seleccion de parametros dependiente de la entrada, disenados como alternativa a los transformers con atencion cuadratica, con coste lineal en la longitud de secuencia durante la inferencia. La variante "SISO" no esta documentada en la informacion disponible, por lo que no se puede confirmar si se refiere a un esquema single-input single-output en la capa de mezcla de estados, a una configuracion de entrenamiento concreta o a otra caracteristica.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla de lo que sugiere el nombre. El repositorio tiene 45,3 GB, lo que para un modelo de 100M de parametros apunta a artefactos adicionales (checkpoints intermedios, estados de optimizador, datos de entrenamiento o pesos en precision alta), pero no se detalla su contenido.

## Capacidades

- Generacion de texto: no confirmada por documentacion; es la capacidad esperada de un modelo de lenguaje basado en Mamba.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Procesamiento de secuencias largas: plausible por la naturaleza SSM de la arquitectura, pero sin datos de longitud de contexto confirmados.

## Casos de uso

- Experimentacion en arquitecturas SSM: el modelo puede servir como base para investigar el comportamiento de variantes Mamba3 a escala de 100M de parametros, comparando su eficiencia en secuencias largas frente a transformers de tamano equivalente. Adecuado por su coste lineal en atencion, aunque requiere acceso aprobado en Hugging Face.
- Prototipado de modelos ligeros en local: con 100M de parametros, un checkpoint de inferencia cabria en GPU de consumo, lo que permite probar generacion de texto en entornos con recursos limitados una vez obtenido el acceso.
- Fine-tuning academico: el tamano reducido facilita experimentos de ajuste supervisado o destilacion en laboratorios con presupuesto de computo modesto, siempre que la licencia (no disponible) lo permita.
- Evaluacion comparativa de SSM frente a transformers: util como punto de comparacion en estudios de perplejidad, velocidad de inferencia y consumo de memoria en tareas de modelado de lenguaje.
- Investigacion sobre eficiencia de inferencia: permite medir throughput y latencia de decodificacion de un SSM de 100M en hardware consumer, un dato escaso en la literatura publica.
- Base para modelos de dominio especifico: si se confirma una licencia permisiva, podria ajustarse para tareas de clasificacion o generacion en nichos concretos con datos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia teorica para 100M de parametros, en FP16 serian aproximadamente 0,2 GB solo de pesos, mas overhead de estado SSM y cache; en cuantizacion de 8 bits o 4 bits seria inferior. No obstante, el repo de 45,3 GB no corresponde a un unico checkpoint de inferencia.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) seria suficiente para un checkpoint de 100M en precision reducida.
- Cabe en GPU consumer: previsiblemente si, para un checkpoint de inferencia aislado; no confirmado por documentacion.
- Opciones de despliegue: no disponible. Los modelos Mamba requieren kernels especificos (por ejemplo, mamba-ssm o implementaciones compatibles); no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SupraLabs/Mamba3-SISO-100M | 100M (segun nombre) | no disponible | no disponible | Gated en Hugging Face |
| Mamba-130M (state-spaces) | 130M | 2048 (entrenamiento tipico) | Apache 2.0 | Publico |
| GPT-2 124M | 124M | 1024 | MIT | Publico |
| Pythia 160M | 160M | 2048 | Apache 2.0 | Publico |

La comparativa se basa en el tamano nominal; no hay datos de rendimiento del modelo de SupraLabs para establecer comparaciones cuantitativas. Frente a Mamba-130M, el modelo de SupraLabs anade la etiqueta "Mamba3" y "SISO", pero sin documentacion que permita verificar mejoras.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni rendimiento, lo que impide evaluar riesgos de alucinacion o sesgo.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; en produccion debe tratarse como no autorizado hasta confirmacion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para equipos y pipelines automatizados.
- Tamano del repositorio desproporcionado (45,3 GB para 100M de parametros): probablemente contiene artefactos no necesarios para inferencia; hay que inspeccionar el contenido tras obtener acceso.
- Arquitectura SSM: requiere kernels y librerias especificas; el soporte en herramientas de despliegue habituales (vLLM, llama.cpp) no esta confirmado y puede ser limitado.
- Sin datos de contexto: no se puede planificar su uso en tareas de contexto largo sin verificar la longitud soportada.
- Riesgo de alucinacion: desconocido por falta de evaluaciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/SupraLabs/Mamba3-SISO-100M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
