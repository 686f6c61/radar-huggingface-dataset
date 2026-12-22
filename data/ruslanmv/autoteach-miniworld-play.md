# ruslanmv/autoteach-miniworld-play

## Resumen

`ruslanmv/autoteach-miniworld-play` es un paquete de demostracion para el entorno 3D Miniworld (Farama Foundation, licencia Apache-2.0) que implementa un agente hibrido: un modelo de clasificacion de imagen de tipo "box model" predice la posicion relativa de una caja roja (izquierda, delante, derecha o no visible) a partir de la imagen en primera persona, y una regla fija determinista convierte esa prediccion en acciones (girar hacia la caja, avanzar cuando esta delante, girar para buscar cuando no se ve).

El autor lo presenta explicitamente como un "test world" y no como un modelo recomendado: el repositorio tiene 0 descargas y 0 likes, y el tamano del repo es de 0.0 GB. La relevancia es metodologica: ilustra un flujo de evaluacion en bucle cerrado (20 habitaciones nuevas, con evidencia por paso en JSONL) y una comparacion honesta frente a politicas triviales (movimiento aleatorio y avanzar siempre).

No se dispone de informacion sobre arquitectura interna del clasificador, numero de parametros, contexto, idiomas ni datos de entrenamiento. La etiqueta de pipeline es `image-classification` y la libreria es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagen en PyTorch; el agente completo es hibrido: modelo + regla fija) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen en primera persona; sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `model.pth` (PyTorch), con `student_manifest.json` para carga segura y verificacion de hash |

## Arquitectura y entrenamiento

El sistema es un agente hibrido de dos componentes. El primero es un modelo de clasificacion de imagen entrenado para responder a la pregunta "donde esta la caja roja?", con cuatro clases de salida: izquierda, delante, derecha o no visible. El segundo es una regla fija y determinista que traduce esa clase en acciones de control: girar hacia la caja, avanzar cuando esta delante y girar para buscarla cuando no es visible. El modelo solo recibe la imagen en primera persona; no hay acceso a estado privilegiado del entorno.

No se han publicado en la informacion disponible datos sobre el numero de tokens o episodios de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. El paquete incluye artefactos de reproducibilidad: `play_manifest.json` (formato `play-package.v1`) con la regla, la evidencia, el veredicto y el comando de re-ejecucion, y ficheros `play-events/play-events-<seed>.jsonl` (formato `play-events.v1`) con cada movimiento de las 20 habitaciones de test y la confianza del modelo.

## Capacidades

- Clasificacion de imagen en primera persona en cuatro clases (izquierda, delante, derecha, no visible) para localizar un objeto diana.
- Navegacion reactiva en un entorno 3D mediante regla fija acoplada al clasificador.
- Ejecucion en bucle cerrado: el agente actua, observa el resultado y vuelve a clasificar en cada paso.
- Registro de evidencia por paso con la confianza del modelo, lo que permite auditoria y reproduccion.
- Carga segura de pesos con verificacion de hash mediante `student_manifest.json`.
- No se documenta soporte de tool calling, agentes multi-paso generales, capacidades multilingues, vision avanzada, audio ni modo de razonamiento.

## Casos de uso

- Banco de pruebas para investigacion en agentes visuales: el paquete sirve como referencia reproducible de evaluacion en bucle cerrado, con 20 habitaciones nuevas, veredicto pre-registrado y comandos de re-ejecucion, adecuado para comparar politicas simples frente a modelos aprendidos.
- Prototipado de navegacion reactiva en entornos 3D: la combinacion de clasificador de cuatro clases y regla fija permite validar rapidamente si una senal visual basta para una tarea de alcance de objetivo, antes de invertir en aprendizaje por refuerzo.
- Docencia y formacion en IA para juegos: el ejemplo muestra de forma explicita la separacion entre percepcion (modelo) y control (regla), y por que un agente hibrido puede superar a politicas triviales (20/20 frente a 4/20 aleatorio y 1/20 avanzando siempre).
- Auditoria de evaluaciones: los ficheros `play-events-<seed>.jsonl` con la confianza por paso permiten analizar donde falla la percepcion y si los aciertos se deben a la regla o al modelo.
- Integracion como entorno de test en pipelines de CI de agentes: el veredicto PASS se define con un criterio cuantitativo (al menos el mejor jugador simple + 40 puntos y al menos 70%), lo que facilita automatizar regresiones.
- Base para extension a mundos mas complejos: el autor senala que el mundo de cuatro habitaciones mas dificil no se ha probado, por lo que el paquete sirve como punto de partida para escalar la evaluacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en 20 habitaciones nuevas (bucle cerrado):

| Jugador | Cajas alcanzadas | Pasos medios |
|---|---|---|
| Este agente (modelo + regla fija) | 20 / 20 | 34 |
| Movimientos aleatorios | 4 / 20 | 164 |
| Avanzar siempre | 1 / 20 | 171 |

Veredicto del autor: PASS, con el criterio fijado antes del test (al menos el mejor jugador simple + 40 puntos y al menos 70%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es de 0.0 GB y no se publican parametros del clasificador).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; por el tipo de tarea (clasificacion de imagen en un entorno 3D sencillo) es previsible que sea ligero, pero no hay datos confirmados.
- Opciones de despliegue: carga directa en PyTorch con `model.pth` y verificacion de hash via `student_manifest.json`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el dato de 34 pasos medios por episodio es el unico indicador de coste computacional publicado.

## Comparativa con modelos similares

| Aspecto | autoteach-miniworld-play | Politica aleatoria | Avanzar siempre |
|---|---|---|---|
| Tipo | Modelo de clasificacion + regla fija | Politica trivial | Politica trivial |
| Parametros | no disponible | no aplica | no aplica |
| Contexto | no disponible | no aplica | no aplica |
| Exito (20 habitaciones) | 20/20 | 4/20 | 1/20 |
| Pasos medios | 34 | 164 | 171 |
| Licencia | apache-2.0 | no aplica | no aplica |
| Disponibilidad | Hugging Face (0 descargas, 0 likes) | no aplica | no aplica |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria (agentes visuales para Miniworld).

## Limitaciones y advertencias

- El propio autor lo etiqueta como "test world" y "not yet a recommended model": no es un modelo listo para produccion.
- Evaluacion limitada a una unica habitacion; el mundo de cuatro habitaciones mas dificil no se ha probado.
- La politica de control es una regla fija escrita a mano: el rendimiento depende tanto de la regla como del clasificador, y no se desglosa la contribucion de cada componente.
- Riesgo de alucinacion de percepcion: el clasificador puede asignar una clase erronea con alta confianza; los ficheros de eventos registran la confianza, pero no se publican tasas de error por clase.
- No hay informacion sobre sesgos, cobertura de idiomas ni robustez ante cambios de iluminacion, texturas o geometria de las habitaciones.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; el entorno Miniworld tiene su propia licencia Apache-2.0.
- Repositorio sin traccion (0 descargas, 0 likes) y sin datos de entrenamiento publicados, lo que dificulta la reproducibilidad completa del clasificador.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-miniworld-play
- Entorno Miniworld (Farama Foundation): https://github.com/Farama-Foundation/Miniworld
- Evidencia en video (referenciada en la model card): `evidence.mp4` en el repositorio
- Artefactos de evaluacion: `play_manifest.json`, `play-events/play-events-<seed>.jsonl`, `student_manifest.json`, `model.pth`
