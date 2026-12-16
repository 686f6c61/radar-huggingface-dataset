# XformAI-india/Mamba2-130M-xrt

## Resumen

Mamba2-130M-xrt es un paquete de pesos cuantizados del modelo AntonV/mamba2-130m-hf, distribuido en el formato propietario `.xrt` del runtime XformAI. Lo publica el usuario XformAI-india y no constituye un modelo nuevo: los pesos son los del modelo base, reempaquetados para su uso con el runtime XformAI. El modelo subyacente es una implementación de Mamba2 de 130 millones de parámetros, una arquitectura de espacio de estados (SSM) con complejidad lineal en la longitud de secuencia.

La relevancia de este repositorio es logística más que arquitectónica: ofrece el mismo modelo base en seis niveles de cuantización (q3 a q16) con tamaños que van de 81 MB a 260 MB, lo que facilita su despliegue en entornos con restricciones de memoria. El autor indica que el tokenizador, la plantilla de chat y las puntuaciones de siguiente token se validaron frente a la librería `transformers` mediante un script de comprobación incluido en el proyecto.

El repositorio tiene un tamaño total de 0,8 GB, licencia MIT heredada del modelo base y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (State Space Model, SSM) |
| Parametros totales | 130 millones (130M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q3, q4, q5, q6, q8, q16 (formato `.xrt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.xrt` (runtime XformAI); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo subyacente, AntonV/mamba2-130m-hf, emplea la arquitectura Mamba2, una familia de modelos de espacio de estados con selección selectiva de estados y complejidad computacional lineal respecto a la longitud de la secuencia, en contraste con la complejidad cuadrática de la atención estándar en transformers. Con 130 millones de parámetros, es un modelo pequeño orientado a experimentación, prototipado y despliegue en recursos limitados.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio XformAI-india no añade entrenamiento: únicamente reempaqueta los pesos del modelo base en cuantizaciones de 3, 4, 5, 6, 8 y 16 bits para el runtime `.xrt`. Según la model card, se verificaron el tokenizador, la plantilla de chat y las puntuaciones de siguiente token contra `transformers` antes de generar los paquetes.

## Capacidades

- Generación de texto autoregresiva basada en el modelo base Mamba2-130M.
- Razonamiento y generación de código: capacidades limitadas por el tamaño de 130M parámetros; no se documentan resultados específicos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se especifican idiomas en la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución mediante el runtime XformAI con pesos cuantizados en formato `.xrt`.

## Casos de uso

- Prototipado de aplicaciones con modelos SSM: el paquete permite probar Mamba2-130M en el runtime XformAI con cuantizaciones desde q3 (81 MB) hasta q16 (260 MB), útil para validar flujos de inferencia antes de escalar a modelos mayores.
- Despliegue en dispositivos con memoria muy restringida: la versión q3 de 81 MB puede ejecutarse en entornos embebidos o contenedores con límites estrictos de RAM, donde un transformer de tamaño comparable sería inviable.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece seis niveles de precisión del mismo modelo, lo que permite medir el impacto de la cuantización en calidad y latencia dentro de un mismo runtime.
- Generación de texto de baja latencia en tareas acotadas: con 130M parámetros y arquitectura SSM de coste lineal, es adecuado para completado de texto o clasificación en streaming con requisitos de latencia bajos.
- Integración en pipelines de CI para verificación de runtime: el script `xrt/tests/family_check.py` y los paquetes permiten comprobar la compatibilidad del runtime XformAI con modelos de la familia Mamba2.
- Base para fine-tuning experimental: al estar bajo licencia MIT y en formato estándar en el modelo base (AntonV/mamba2-130m-hf), puede servir como punto de partida para ajustes específicos antes de reempaquetar en `.xrt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 81 MB (q3) y 260 MB (q16) solo para los pesos; el consumo real depende de la implementación del runtime XformAI y de la longitud de contexto.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en cualquier GPU consumer moderna e incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre (GTX 1050, RTX 3060, RTX 4090, etc.), y previsiblemente en CPU.
- Opciones de despliegue: runtime XformAI (formato `.xrt`); para el modelo base, `transformers` y las herramientas estándar de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamba2-130M-xrt (este) | 130M | no disponible | no disponible | MIT | Hugging Face, formato `.xrt` |
| AntonV/mamba2-130m-hf (modelo base) | 130M | no disponible | no disponible | MIT | Hugging Face, formato transformers |
| Mamba2-370M (referencia de la familia) | 370M | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| GPT-2 124M | 124M | 1024 tokens | benchmarks públicos de la familia GPT-2 | MIT | Hugging Face |

La comparativa se limita a señalar que el paquete XformAI no difiere en parámetros ni arquitectura de su modelo base; la diferencia es el formato de pesos y las cuantizaciones disponibles. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base.
- Riesgo de alucinación: con 130M parámetros, el riesgo de generación factual incorrecta es alto; no se recomienda para tareas que exijan precisión factual sin verificación.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial, siempre que se conserve el aviso de copyright; los pesos son los del modelo base bajo su licencia.
- Formato propietario: los pesos `.xrt` solo son utilizables con el runtime XformAI; para otros entornos debe recurrirse al modelo base AntonV/mamba2-130m-hf.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Sin pipeline declarado: la ficha de Hugging Face no especifica tarea (`pipeline: no disponible`), por lo que la integración con herramientas estándar requiere configuración manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/Mamba2-130M-xrt
- Modelo base: https://huggingface.co/AntonV/mamba2-130m-hf
