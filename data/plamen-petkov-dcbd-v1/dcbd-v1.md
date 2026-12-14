# plamen-petkov-dcbd-v1/dcbd-v1

## Resumen

Dynamic causal-behavioral decoder V1 (dcbd-v1) es un módulo de PyTorch de pequeño tamaño (2.991.918 parámetros) desarrollado por Plamen Petkov, investigador independiente, para el estudio offline de dinámicas de comunicación, acceso a información y respuesta en el entorno multiagente MPE2 `simple_reference_v3`. No es un modelo de lenguaje: es un decodificador recurrente con atención de contexto que combina predicción condicionada por historial, lectura de registros sensible al autor, dinámicas aprendidas e integración con un simulador conocido.

El modelo se distribuye como un `state_dict` de CPU junto con tensores de normalización en `decoder/trained.pt`, y requiere un paquete local `decoder` para cargarse; no hay auto-loader de Transformers ni endpoint de inferencia alojado. Su propósito es la investigación controlada: comparar ejecuciones emparejadas para medir efectos de tratamiento sobre el acceso a información oculta, no producir predicciones operativas calibradas.

Es relevante ahora porque ejemplifica una línea de trabajo poco común: modelos pequeños, auditables y acoplados a simuladores, orientados a la interpretabilidad de sistemas multiagente más que a tareas generativas generales. La licencia Apache-2.0 permite reutilización comercial del código y pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador recurrente con atención de contexto, predicción condicionada por historial, dinámicas aprendidas e integración con simulador (módulo PyTorch personalizado) |
| Parametros totales | 2.991.918 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre pares de vistas de una trayectoria en un instante de emisión soportado) |
| Tipos de cuantizacion | no disponible (se distribuye como `state_dict` de CPU en `decoder/trained.pt`) |
| Idiomas soportados | no disponible (no es un modelo lingüístico; los símbolos de comunicación son aprendidos) |
| Licencia | Apache-2.0 (código y pesos); documentación científica y datos de investigación bajo CC BY 4.0 |
| Formato de pesos | `state_dict` de PyTorch (`decoder/trained.pt`) con tensores de normalización; carga con `weights_only=True` y verificación de digest |

## Arquitectura y entrenamiento

El modelo es un decodificador recurrente con pares de observadores, atención de contexto, predicción condicionada por historial, lecturas de registro sensibles al autor, dinámicas aprendidas y una regla de integración con un simulador conocido. Sus tres escenarios de objetivos futuros emplean un prior experimental especificado; el modelo no infiere una distribución universal de planificación. La exportación incluye el `state_dict` de CPU y los tensores de normalización, con coincidencia estricta de tensores en la carga.

El entrenamiento usó familias de simulador emparejadas de 24 pares de políticas de entrenamiento y seis de validación, con replay previo solo de entrenamiento. La evaluación independiente fija C11 usó 16 pares adicionales con SiLU o GELU, ocho arranques, tres planificaciones y doce brazos. La tarea del actor minimizó la distancia de equipo. El entrenamiento histórico del decodificador empleó AdamW con pérdidas de trayectorias, estado, efectos de intervención, reacción, riesgo y distribuciones predictivas. El despliegue no actualiza pesos. La implementación y documentación contaron con asistencia de IA (ChatGPT y Codex).

## Capacidades

- Predicción de trayectorias condicionales y pronósticos marginales a partir de pares de vistas de una trayectoria.
- Lectura de registros sensibles al autor, con acceso completo (incluye activaciones ocultas) o limitado (elimina un paquete prescrito de campos).
- Estimación de incertidumbre con umbrales de validación y avisos (`warnings`) por resultado.
- Integración con el simulador MPE2 `simple_reference_v3` mediante una regla de integración conocida.
- Soporte de tres escenarios de objetivos futuros bajo un prior experimental especificado.
- Comunicación multiagente con símbolos aprendidos (no lingüísticos).
- No soporta tool calling, function calling, agentes multi-paso generales, visión, audio ni modo de razonamiento tipo thinking.

## Casos de uso

- Estudio de comunicación aprendida en entornos multiagente: el modelo permite comparar ejecuciones emparejadas con y sin acceso a información oculta para aislar efectos de tratamiento sobre las dinámicas de respuesta.
- Análisis de acceso a información en MPE2: con acceso completo o limitado a campos prescritos, se puede medir cómo cambia la predicción de trayectorias según la información disponible.
- Evaluación de incertidumbre en simulaciones: los pronósticos marginales y los avisos de umbral de validación sirven para estudiar cobertura de intervalos (90 % central reportado: 75,26 %) en regímenes controlados.
- Reproducción de experimentos de investigación: el paquete local y el `state_dict` con digest permiten replicar el pipeline de evaluación C11 con los 16 pares adicionales.
- Docencia sobre sistemas multiagente: un modelo de ~3 M de parámetros que cabe en CPU facilita demostraciones de dinámicas de comunicación e intervención sin infraestructura GPU.
- Auditoría de metodología experimental: la separación entre efectos medidos en ejecuciones emparejadas y probabilidades no calibradas es un caso práctico para formar criterio sobre validez externa.
- Prototipado de decodificadores acoplados a simulador: sirve como base para extender a otros entornos MPE2 con reglas de integración propias.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---|
| Efecto de tablero oculto, MSE agrupado | 0,012481 |
| Ganancia relativa frente al mejor control neuronal aplicable | 4,16 % [2,91 %, 5,30 %] |
| Ganancia de efecto retardado oculto frente al mejor control elegible (incluido cero) | 1,01 % [−0,54 %, 1,82 %] |
| Planificación anunciada, MSE agrupado | 0,002682 |
| Cobertura del intervalo central del 90 % | 75,26 % |
| Aceptación conjunta | Fallida: 14/20 comparaciones superadas, 41/42 medidas históricas dentro de tolerancia |

El bootstrap remuestrea pares de políticas. Las cantidades son reducciones de pérdida media, no porcentajes de predicciones correctas. La incertidumbre reportada tiene soporte poblacional limitado y no reclama calibración externa.

## Requisitos de hardware

- Inferencia en CPU: el `state_dict` es de CPU y el modelo tiene ~3 M de parámetros; no requiere GPU.
- VRAM estimada: no aplicable en la configuración de referencia; en GPU el peso en fp32 ocuparía del orden de 12 MB, aunque no se documenta soporte GPU.
- GPU recomendadas: no disponible; el autor no especifica requisitos de GPU.
- Cabe en cualquier GPU de consumo y en CPU sin problema por tamaño.
- Opciones de despliegue: paquete local `decoder` con `from decoder import Decoder, Stream, fixture`; sin vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (decodificadores acoplados a simulador multiagente MPE2 con estimación de incertidumbre).

## Limitaciones y advertencias

- Uso previsto exclusivamente offline para estudio de dinámicas en MPE2 `simple_reference_v3`; fuera de alcance: diagnosticar intención o consciencia, seguridad en el mundo real, control de agentes, pronóstico de poblaciones arbitrarias de agentes y presentar sus probabilidades como riesgo operativo calibrado.
- La mezcla oculta puede regresar fuertemente con otras distribuciones de planificación.
- La cobertura del intervalo central del 90 % es del 75,26 %, por debajo de lo nominal; no hay garantía de calibración externa.
- La aceptación conjunta de la evaluación falló (14/20 comparaciones superadas).
- Los tests actuales no pueden separar todas las fuentes de información.
- La incertidumbre reportada tiene soporte poblacional limitado.
- No es un modelo de lenguaje: no soporta idiomas naturales, tool calling ni generación de texto general.
- Requiere el paquete local `decoder` y verificación de digest; no hay endpoint alojado ni auto-loader de Transformers.
- Licencia Apache-2.0 para código y pesos originales; documentación científica y datos de investigación bajo CC BY 4.0; los paquetes externos conservan sus propias licencias.
- Implementación y documentación asistidas por IA, lo que conviene tener en cuenta al auditar el código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plamen-petkov-dcbd-v1/dcbd-v1
- Repositorio GitHub: https://github.com/plamenp854-max/dynamic-causal-behavioral-decoder
- Alcance de licencia original: https://github.com/plamenp854-max/dynamic-causal-behavioral-decoder/blob/22253cfee7ecd7708a0ecb8dc71e22bf56db15eb/LICENSE.md
- Guía de inicio rápido local: `QUICKSTART.md` (incluida en el repositorio)
