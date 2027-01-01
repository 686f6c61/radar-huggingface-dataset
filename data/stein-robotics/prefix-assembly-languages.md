# stein-robotics/prefix-assembly-languages

## Resumen

`stein-robotics/prefix-assembly-languages` es un repositorio de investigación de Stein Robotics que publica dos vocabularios de prefijos entrenados (prefix-tuning) para SmolLM2-135M-Instruct: un "controller" de reglas de retroalimentación discreta y una "machine" de registro con acarreo y memoria indexada. No se ha ajustado ningún peso del modelo base: los ficheros `controller.safetensors` y `machine.safetensors` contienen únicamente parámetros de prefijo que un ensamblador propio convierte en claves y valores en cada capa de atención.

El modelo resuelve un problema muy concreto: dotar a un transformer pequeño de 135 millones de parámetros de la capacidad de ejecutar programas estructurados (suma de diez dígitos, multiplicación de una cifra, control de reglas) sin reentrenar sus pesos. La relevancia radica en que demuestra que un mecanismo de prefijos compilados por adición de vectores puede sustituir al ajuste fino para tareas de ejecución de programas, con una huella de almacenamiento de apenas 0,1 GB.

El repositorio incluye además dos estudios posteriores sobre SmolVLM-256M-Instruct (Atari y un juego de cruce de carretera con instrucciones verificadas en Lean). La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct) con prefix-tuning en las capas de atención |
| Parámetros totales | No disponible (los ficheros contienen solo parámetros de prefijo: 30 capas × 192 coordenadas por canal) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (+ JSON de vocabulario y orden) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. Sobre él se aplican dos vocabularios de prefijos: el "controller" (8 posiciones compartidas + 25 reglas, con 15 filas primitivas nombradas) y la "machine" (8 posiciones compartidas + 32 instrucciones, con 66 filas primitivas y 32 filas de dirección `A`). Los tensores almacenan desplazamientos en unidades de las escalas iniciales de clave y valor, con dos canales (key y value) y 30 capas de 192 coordenadas por canal. Cada forma compila añadiendo los vectores de los campos nombrados a una base compartida `B` y anteponiendo las posiciones compartidas `C`.

El entrenamiento se realizó mediante actualizaciones incrementales: 1.000 actualizaciones para el controller y 1.600 actualizaciones de registro-máquina más 1.200 de memoria para la machine (el recuento final de 700 pasos corresponde a la etapa final). Cada actualización usó 24 páginas generadas. No hubo RLHF ni DPO: el mecanismo es prefix-tuning puro con pesos congelados del modelo base. La revisión del checkpoint base usada es `12fd25f77366fa6b3b4b768ec3050bf629380bac`, y los prefijos son específicos de ese checkpoint, tokenizador, texto de inicialización y formato de ejecución.

## Capacidades

- Generación de texto y razonamiento estructurado limitado a tareas de ejecución de programas.
- Ejecución de programas de máquina de registro con acarreo y memoria indexada (suma de diez dígitos, multiplicación de una cifra).
- Control mediante reglas de retroalimentación discreta (dos condiciones de entrada y una fuerza; las lecturas actuales seleccionan la regla).
- Compilación de programas a claves y valores en cada capa de atención mediante un ensamblador propio.
- Capacidades vision-language en el estudio `atari/` con SmolVLM-256M-Instruct (Freeway, Pong, Skiing desde la pantalla del juego).
- Ejecución de instrucciones verificadas en Lean en un juego de cruce de carretera (estudio `pal-crossing`).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso genérico: no disponible (solo trazas de programa).
- Multilingüe: únicamente inglés.

## Casos de uso

- Ejecución de aritmética verificable en entornos embebidos: la machine ejecuta sumas de diez dígitos (29 de 30 correctas) y multiplicaciones de una cifra con trazas exactas, lo que permite usarla como calculadora simbólica auditable frente a la aritmética aproximada de un LLM pequeño.
- Control de sistemas reactivos con reglas discretas: el controller implementa reglas de retroalimentación que seleccionan la acción según dos condiciones de entrada, adecuado para simuladores de lazo cerrado (29.622 acciones simuladas coincidentes con la referencia).
- Investigación en interpretabilidad de transformers: al separar los prefijos de los pesos, permite estudiar cómo el mecanismo de atención implementa el contador de programa de una máquina virtual sin modificar el modelo base.
- Prototipado de agentes que ejecutan código de bajo nivel: el ensamblador convierte programas en vectores por campo, útil para experimentos de programación neuro-simbólica con modelos de 135M.
- Visión para agentes que juegan a Atari: el prefijo de `atari/` permite que SmolVLM-256M-Instruct ejecute programas para Freeway, Pong y Skiing a partir de la pantalla del juego.
- Verificación de intenciones alineadas con Lean: el estudio `pal-crossing` demuestra que un SmolVLM-256M-Instruct puede seguir instrucciones verificadas formalmente en un juego de cruce de carretera reutilizando los vectores del estudio Atari.
- Evaluación comparativa de técnicas de adaptación: sirve como referencia para medir coste de almacenamiento (0,1 GB) y rendimiento de prefix-tuning frente a ajuste fino completo en tareas estructuradas.

## Benchmarks y rendimiento

Datos publicados en la model card (resultados de desarrollo):

| Prefijo | Tarea | Ejecución | Resultado |
|---|---|---|---|
| Released machine | Suma de diez dígitos | El harness arrastra el estado generado cada 8 ciclos | 29 de 30 sumas correctas |
| Released machine | Multiplicación, dígito de unidades | Una generación ininterrumpida | 10 de 20 trazas exactas |
| Extended machine | Multiplicación, dígito de unidades | Una generación ininterrumpida | 20 de 20 trazas exactas |
| Controller | Reglas de retroalimentación | Simulación | 29.622 acciones coincidentes con la referencia |

Nota: el "extended machine" (7 × 3) es un checkpoint separado entrenado con 500 actualizaciones adicionales y un filtro de entrenamiento revisado; no forma parte de esta release. No hay datos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el modelo base tiene 135M de parámetros, lo que permite inferencia en CPU (los ejemplos se ejecutan con `--cpu`).
- GPU recomendadas: no disponible; por tamaño (135M), cualquier GPU consumer puede alojarlo.
- Cabe en GPU consumer: sí, por el tamaño del modelo base (135M), aunque los requisitos exactos de memoria no están documentados.
- Opciones de despliegue: los ejemplos oficiales usan un ensamblador propio y un pipeline de generación de texto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la model card advierte que un pipeline estándar de text generation no aplica estos prefijos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| stein-robotics/prefix-assembly-languages | 135M sobre SmolLM2 (prefijos) | No disponible | Apache 2.0 | Hugging Face + GitHub | Prefix-tuning para ejecución de programas |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | No disponible | Apache 2.0 | Hugging Face | Modelo base |
| HuggingFaceTB/SmolVLM-256M-Instruct | 256M | No disponible | Apache 2.0 | Hugging Face | Visión-lenguaje usado en los estudios `atari` y `pal-crossing` |

No se dispone de modelos comparables equivalentes publicados en la información proporcionada.

## Limitaciones y advertencias

- Los prefijos son específicos del checkpoint base `12fd25f77366fa6b3b4b768ec3050bf629380bac`, tokenizador, texto de inicialización y formato de ejecución; cambiar de checkpoint invalida los prefijos.
- Un pipeline estándar de generación de texto no aplica estos prefijos; se requiere el ensamblador propio del repositorio.
- Resultados de desarrollo para tareas estructuradas: combinaciones de primitivas no vistas y trazas más largas pueden fallar.
- La multiplicación de una cifra con la machine publicada solo alcanza 10 de 20 trazas exactas en una generación ininterrumpida; el checkpoint que obtiene 20 de 20 no está incluido.
- El controller publicado evaluado con listados de texto usa intérpretes entrenados por separado; los checkpoints de esta release implementan ensamblaje directo.
- No hay datos publicados de MMLU, HumanEval, GSM8K ni benchmarks generalistas.
- Idiomas: solo inglés.
- Riesgo de alucinación: no evaluado fuera de los entornos de simulación controlados.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y copyright; los resultados se emiten sin garantías.

## Enlaces

- Hugging Face: https://huggingface.co/stein-robotics/prefix-assembly-languages
- Subcarpeta `atari/`: https://huggingface.co/stein-robotics/prefix-assembly-languages/tree/main/atari
- README de `atari/`: https://huggingface.co/stein-robotics/prefix-assembly-languages/blob/main/atari/README.md
- Estudio Prefix Assembly Languages: https://steinrobotics.no/research/prefix-assembly/
- Estudio Atari: https://steinrobotics.no/research/pal-atari/
- Estudio AI Alignment: Lean Verified Intent: https://steinrobotics.no/research/pal-crossing/
- Repositorio GitHub: https://github.com/Stein-Robotics/prefix-assembly-languages
- Código Lean (crossing): https://github.com/Stein-Robotics/prefix-assembly-languages/tree/main/crossing
- Evidencias de la machine publicada: https://github.com/Stein-Robotics/prefix-assembly-languages/blob/main/evidence/one_page_m2.json
- Evidencias de la machine extendida: https://github.com/Stein-Robotics/prefix-assembly-languages/blob/main/evidence/prog_op_1.json
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base SmolVLM-256M-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
