# tarat122/open-pi-runs

## Resumen

open-π1 es una reconstrucción abierta, no oficial y de pequeno tamano del modelo π1 de Physical Intelligence, orientada a vision-language-action (VLA) para robótica. El modelo combina tres componentes: el modelo de lenguaje Qwen3-1.7B-Base, el codificador visual SigLIP 2 Large (patch 16, 256 px) y un experto de acciones basado en flow matching, sumando aproximadamente 2.5B parámetros en total.

El repositorio `tarat122/open-pi-runs` no contiene un modelo final, sino el conjunto de ejecuciones de entrenamiento en vivo ("training runs") que el autor publica a medida que avanzan, con checkpoints intermedios y finales, resultados de simulador y registros de entrenamiento. El objetivo es que cualquiera pueda seguir el progreso o reutilizar un checkpoint concreto.

Su relevancia radica en que ofrece una alternativa reproducible y con licencia Apache-2.0 a los modelos VLA propietarios del sector, entrenada sobre datos abiertos de robótica (BridgeData V2, CC BY 4.0). No obstante, el propio autor advierte de que son checkpoints en desarrollo y no un modelo terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): LLM Qwen3-1.7B-Base + codificador visual SigLIP 2 Large patch16-256 + experto de acciones con flow matching |
| Parametros totales | ~2.5B (Qwen3-1.7B + SigLIP 2 Large + experto de acciones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`): `latest.pt` (checkpoint reanudable con estado del optimizador) y `final.pt` (pesos al final de la ejecución) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA de π1: un backbone de lenguaje (Qwen3-1.7B-Base) y un codificador visual (SigLIP 2 Large, patch 16, 256 px) alimentan un experto de acciones entrenado con flow matching, técnica de generación de trayectorias continuas de acción. El repositorio está organizado por ejecuciones identificadas por run id (por ejemplo `s2a-qwen3-1` para la etapa 2a), lo que sugiere un entrenamiento por fases.

Los datos de entrenamiento provienen del dataset `tarat122/open-pi-bridge-frames`, construido a partir de BridgeData V2 (CC BY 4.0). No se dispone de información sobre el número exacto de tokens, la composición detallada del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO; tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico guiado por visión e instrucciones en lenguaje natural (vision-language-action).
- Generación de acciones mediante flow matching, adecuada para trayectorias continuas de manipuladores.
- Comprensión visual a través del codificador SigLIP 2 Large.
- Razonamiento y comprensión del lenguaje heredados de Qwen3-1.7B-Base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking), visión o audio adicionales: no disponibles.

## Casos de uso

- Manipulación robótica en simulación: los checkpoints incluyen resultados de simulador (`results.json`, `gate-*.json`) y pueden evaluarse directamente en entornos simulados para reproducir las curvas de aprendizaje del autor.
- Investigación en modelos VLA: sirve como base reproducible para estudiar el efecto de distintas fases de entrenamiento (por ejemplo, la etapa 2a) sobre el rendimiento del experto de acciones.
- Reentrenamiento o ajuste fino sobre datos propios: al estar bajo Apache-2.0 y basarse en Qwen3 y SigLIP 2 (ambos Apache-2.0), es viable adaptarlo a nuevos conjuntos de demostraciones robóticas.
- Benchmarking de flow matching en robótica: permite comparar el experto de acciones frente a alternativas de difusión o regresión directa en tareas de BridgeData V2.
- Prototipado académico de bajo coste: con ~2.5B parámetros totales, es más ligero que los VLA propietarios y puede ejecutarse en infraestructura de investigación modesta.
- Seguimiento de entrenamiento en abierto: los logs y las páginas de ejecución (`run-page/`) permiten auditar el proceso de entrenamiento y detectar inestabilidades antes de usar un checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye resultados de simulador por ejecución (`results.json`, `gate-*.json`), pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con ~2.5B parámetros en precisión completa se situaría en torno a 10-12 GB, y en cuantización de 8 bits o 4 bits podría reducirse a rangos de 4-8 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, sería plausible en tarjetas con 12-16 GB o más, pero el repositorio no lo documenta.
- Opciones de despliegue: no disponible; los pesos están en formato PyTorch (`.pt`), no en GGUF ni safetensors, y el código de referencia está en github.com/TarunTomar122/open-pi.
- Latencia y throughput: no disponible.
- Nota: el tamaño del repositorio es de 380.2 GB, ya que agrupa múltiples ejecuciones con checkpoints y estado del optimizador; no es necesario descargarlo completo para usar una sola ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-π1 (este repositorio) | ~2.5B | no disponible | resultados de simulador por ejecución, sin cifras publicadas | Apache-2.0 | checkpoints en HF, código en GitHub |
| π1 (Physical Intelligence) | no disponible | no disponible | no disponible | propietaria | no disponible públicamente |
| OpenVLA | no disponible en esta información | no disponible | no disponible | no disponible | no disponible |
| Octo | no disponible en esta información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa fiable con alternativas VLA.

## Limitaciones y advertencias

- Son checkpoints en desarrollo ("work-in-progress"), no un modelo terminado; el autor recomienda leer los resultados de cada ejecución antes de usarlos.
- El repositorio agrupa múltiples ejecuciones y pesa 380.2 GB; es necesario seleccionar una ejecución concreta y no descargar el conjunto completo.
- Los checkpoints `latest.pt` incluyen estado del optimizador y se sobrescriben durante el entrenamiento; para uso estable debe preferirse `final.pt`.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la documentación; al integrar un LLM de 1.7B en un pipeline robótico, las salidas de lenguaje deben validarse antes de ejecutar acciones.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia: Apache-2.0 para código y pesos del modelo; los datos de BridgeData V2 son CC BY 4.0 y requieren atribución.
- Caveats para producción: no hay documentación sobre cuantización, despliegue en servidores de inferencia ni métricas de latencia; el modelo está orientado a investigación, no a producción.

## Enlaces

- Hugging Face: https://huggingface.co/tarat122/open-pi-runs
- Proyecto open-π1: https://taruntomar122.github.io/open-pi/
- Código: https://github.com/TarunTomar122/open-pi
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset: https://huggingface.co/datasets/tarat122/open-pi-bridge-frames
- BridgeData V2: https://rail-berkeley.github.io/bridgedata/
