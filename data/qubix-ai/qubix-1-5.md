# qubix-ai/qubix-1.5

## Resumen
qubix-1.5 es un adaptador PEFT (LoRA) sobre el modelo base microsoft/phi-1_5, publicado por qubix-ai en Hugging Face bajo licencia MIT. El modelo resuelve la tarea de generacion de texto a partir de una base compacta de tipo phi-1.5, ampliamente conocida por su rendimiento en codigo y razonamiento basico con un coste computacional reducido. Su relevancia actual es limitada: el repositorio registra cero descargas y cero likes en la fecha de consulta, lo que indica que se trata de un lanzamiento incipiente o de uso interno.

El repo pesa 0,7 GB en total, lo que sugiere pesos en formato flojo con cuantizaciones GGUF incluidas, aunque el autor no publica la composicion exacta del paquete. No se ecuentran en la model card datos sobre arquitectura, contextos o distribucion de entrenamiento; toda la informacion disponible se limita a metadatos y etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre microsoft/phi-1_5) |
| Parametros totales | no disponible (recuento sin verificar en el repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (etiqueta del repositorio); esquemas concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PEFT (adaptador LoRA) y GGUF |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del adaptador ni el procedimiento de entrenamiento. Por los metadatos se deduce que se trata de un afinado mediante LoRA sobre el modelo base microsoft/phi-1_5, un transformer denso de aproximadamente 1.300 millones de parametros. Se desconocen el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto usada durante el ajuste y la existencia de fases de RLHF o DPO.

Tampoco se documentan innovaciones tecnicas adicionales: no hay referencias a decodificacion especulativa, atencion lineal ni mecanismos mixtos. Para obtener detalles sobre la arquitectura del modelo base, es necesario consultar la documentacion de microsoft/phi-1_5.

## Capacidades
- Generacion de texto en dominios generales: el adaptador hereda la ventana de phi-1_5, aunque la longitud exacta no esta documentada.
- Razonamiento basico y tareas numericas simples: por herencia del modelo base, que fue entrenado con datos sinteticos y de codigo.
- Codigo: phi-1_5 se diseno para generacion de codigo; se espera que el adaptador conserve esta capacidad, aunque no se han publicado evaluaciones.
- Tool calling y function calling: no disponible.
- Soporte agentico o razonamiento multietapa: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito: no disponible.

## Casos de uso
- Prototipado de asistentes de codigo en local: el paquete GGUF permite ejecutar inferencia en maquinas con poca VRAM; la base phi-1.5 es adecuada para autocompletar fragmentos cortos en editores o notebooks.
- Educacion en programacion: generacion de explicaciones y ejemplos sencillos en Python dentro de un entorno de bajo coste, sin depender de servicios en la nube.
- Ajustes de dominio sobre phi-1.5: si el objetivo es experimentar con LoRA, el repositorio es un punto de partida reutilizable con licencia MIT para crear variantes especializadas.
- Evaluacion de pipelines PEFT: permite probar cadenas de carga con la libreria peft (merge del adaptador, exportacion a GGUF) antes de invertir en modelos mayores.
- Automatizacion de tareas de texto estructurado: generacion de resumentes breves o extraccion de campos simples en lotes, con despliegue en CPU mediante llama.cpp y GGUF.
- Investigacion experimenal: comparativa de tecnicas de fine-tuning sobre modelos pequenos, al existir el adaptador como artefacto reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio ocupa 0,7 GB, lo que sugiere que el adaptador LoRA y las cuantizaciones GGUF caben en cualquier GPU consumer con 8 GB o incluso en memoria compartida mediante llama.cpp.
- Para cargar el modelo base phi-1_5 en precision completa (FP16) se necesitan aproximadamente 2,6-3 GB de VRAM; en cuantizacion de 4 bits, del orden de 1 GB.
- GPU recomendadas: cualquier RTX 3060/4060 o superior; tambien A10G, L4 o A100 para servir en produccion.
- Cabe en GPU consumer, incluso en portatiles con GPU integrada mediante及有关 load de llama.cpp.
- Despliegue: llama.cpp, Ollama u otros motores compatibles con GGUF; PEFT + transformers para cargar el adaptador con el base phi-1_5.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qubix-1.5 (adaptador PEFT) | no disponible | no disponible | MIT | Repo 0,7 GB; base: phi-1_5 |
| microsoft/phi-1_5 (base) | ~1,3 B (dato de conocimiento publico, no en la ficha) | 2.048 tokens (dato de conocimiento publico) | MIT | Referencia para el adaptador |
| Phi-1.5 (autor de base) | ~1,3 B | 2.048 tokens | MIT | Mismo linaje; el adaptador no aporta datos de mejora verificados |
| Modelos genericos 1-2 B (p. ej. TinyLlama) | ~1,1 B | 2.048 tokens | Apache 2.0 | Alternativa generalista |

## Limitaciones y advertencias
- No hay documentacion sobre datos de entrenamiento, sesgos o idiomas: el comportamiento distribuido no es predecible.
- Riesgo de alucinacion alto en tareas factuales dado el tamano pequeno del modelo base.
- Contexto corto (el de phi-1_5, no documentado en la ficha) que limita conversaciones largas.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el rendimiento y los sesgos del adaptador recae en el usuario.
- Repositorio sin historial de descargas ni evaluaciones publicas: madurez baja para produccion.
- No se han verificado cuantizaciones ni formatos distintos de PEFT/GGUF.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/qubix-ai/qubix-1.5
- Modelo base: https://huggingface.co/microsoft/phi-1_5
- Libreria PEFT: https://huggingface.co/docs/peft
- Documentacion de GGUF/llama.cpp: https://github.com/ggerganov/llama.cpp
