# perihelion-labs/transit-candidate-screen

## Resumen

Perihelion Labs: Transit candidate screening es un modelo de clasificación tabular publicado por perihelion-labs en Hugging Face. No es un modelo de lenguaje ni un transformer: se trata de un árbol de decisión supervisado entrenado sobre 640 ejemplos sintéticos generados con semilla fija 1729, y serializado como JSON portable. Su función es clasificar candidatos de tránsito estelar a partir de cinco variables numéricas (profundidad, ruido, número de tránsitos observados, asimetría de forma y desplazamiento de centroide).

El modelo se presenta explícitamente como una ilustración de pipeline de datos sintéticos y clasificación ligera, no como una herramienta astronómica validada. La model card advierte que los datos de entrenamiento provienen de muestreo aleatorio sembrado sobre rangos de entrada y reglas de dominio simplificadas, no de mediciones reales.

Su relevancia práctica es limitada: sirve como ejemplo reproducible de extremo a extremo (generación de datos sintéticos, entrenamiento, serialización e inferencia sin dependencias) y como banco de pruebas para pipelines tabulares mínimos. La inferencia requiere únicamente Python 3, sin red ni dependencias de terceros, y no es compatible con los pipelines automáticos de Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Árbol de decisión supervisado (clasificación tabular), no transformer |
| Parámetros totales | no disponible (árbol serializado en JSON; número de nodos no publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 5 variables numéricas) |
| Tipos de cuantización | no aplica (pesos en JSON portable) |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF) |

Variables de entrada documentadas: `depth_ppm`, `noise_ppm`, `observed_transits`, `shape_asymmetry`, `centroid_shift_px`.

## Arquitectura y entrenamiento

El modelo es un árbol de decisión supervisado ajustado sobre 640 ejemplos generados de forma determinista mediante muestreo aleatorio sembrado (semilla 1729) sobre rangos de entrada y reglas de dominio simplificadas. No hay fases de preentrenamiento, RLHF ni DPO, ni se emplean datos astronómicos reales. El conjunto de datos de entrenamiento se publica como `perihelion-labs/transit-candidate-screen-data`.

La innovación técnica, si puede llamarse así, es la portabilidad: los parámetros del árbol se serializan como JSON y la inferencia se ejecuta con Python 3 puro, sin red ni dependencias de terceros. Esto contrasta con los checkpoints de transformer habituales y hace que el artefacto sea trivial de auditar, versionar y desplegar en entornos restringidos. No hay decodificación especulativa, atención lineal ni mecanismos propios de modelos generativos.

## Capacidades

- Clasificación binaria tabular de candidatos de tránsito (salida de ejemplo: `reject`).
- Procesamiento de cinco variables numéricas de entrada por instancia.
- Inferencia determinista sin acceso a red ni dependencias externas.
- Ejecución en Python 3 puro mediante la clase `Model` del módulo `inference`.
- Reproducibilidad completa del pipeline de datos sintéticos (semilla fija 1729).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento extendido.
- No es compatible con pipelines automáticos de Transformers.

## Casos de uso

- Docencia y demostración de pipelines tabulares: sirve para ilustrar el ciclo completo de generación de datos sintéticos, entrenamiento, serialización e inferencia en un cuaderno o script único, sin infraestructura adicional.
- Pruebas de integración en CI: al no tener dependencias, se puede incluir como caso de prueba ligero que valide el contrato de entrada/salida de un servicio de clasificación antes de conectar el modelo real.
- Prototipado de esquemas de features: las cinco variables documentadas sirven como plantilla para definir contratos de datos en un sistema de screening astronómico real, que luego se sustituiría por un modelo validado.
- Ejemplo de auditoría de modelos: el JSON serializado permite inspeccionar el árbol nodo a nodo, útil para enseñar interpretabilidad de modelos de decisión.
- Despliegue en entornos air-gapped: al requerir solo Python 3, puede ejecutarse en sistemas sin acceso a red ni gestores de paquetes, como ejercicio de referencia.
- Generación de datos sintéticos reproducibles: el dataset asociado y la semilla fija permiten reproducir exactamente el conjunto de entrenamiento para experimentos controlados de metodología.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Accuracy (held-out) | 0,975 |
| Ejemplos de test | 160 |
| Predicción de ejemplo | reject |

Los ejemplos de test proceden del mismo dominio ilustrativo y quedaron excluidos del entrenamiento. No se han publicado comparaciones con otros modelos ni métricas de latencia o throughput. La accuracy de 0,975 no constituye evidencia de generalización a datos reales, según advierte la propia model card.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU.
- CPU: cualquier procesador capaz de ejecutar Python 3; el árbol es de tamaño reducido.
- GPU recomendadas: ninguna; no hay soporte GPU documentado.
- Cabe en cualquier equipo consumer, incluidos Raspberry Pi y entornos embebidos con Python 3.
- Opciones de despliegue: importación directa del módulo `inference` en Python 3; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por la naturaleza del árbol, la inferencia es de orden de microsegundos por instancia, aunque no se publica medición.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Contexto | Rendimiento publicado |
|---|---|---|---|---|---|
| perihelion-labs/transit-candidate-screen | Árbol de decisión tabular | 5 variables numéricas | Apache-2.0 | no aplica | accuracy 0,975 en test sintético |
| Modelos astronómicos de detección de tránsitos (p. ej. redes neuronales sobre curvas de luz) | Redes profundas sobre series temporales | Curvas de luz completas | variable | no aplica | no disponible |
| Clasificadores tabulares genéricos (scikit-learn, XGBoost) | Árboles/boosting | Features tabulares | BSD/MIT/Apache | no aplica | dependen del dataset |

No se dispone de comparaciones directas publicadas con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos generados por muestreo sembrado y reglas simplificadas; no hay mediciones astronómicas reales.
- La accuracy de 0,975 se mide en el mismo dominio ilustrativo y no es evidencia de generalización al mundo real.
- Entradas fuera de los rangos documentados o de temáticas distintas pueden producir predicciones poco fiables.
- No debe usarse para decisiones con consecuencias sin validación independiente, tal como advierte el autor.
- No es compatible con pipelines de Transformers ni con formatos de pesos estándar (safetensors, GGUF).
- Solo documentado en inglés; sin soporte multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero la falta de validación científica desaconseja cualquier aplicación en producción astronómica.
- El repositorio registra 0 descargas y 3 likes en el momento de la consulta; se trata de un prototipo de muy baja adopción.

## Enlaces

- Hugging Face: https://huggingface.co/perihelion-labs/transit-candidate-screen
- Dataset de entrenamiento: https://huggingface.co/datasets/perihelion-labs/transit-candidate-screen-data
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
