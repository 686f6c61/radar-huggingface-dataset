# station124512/connectailab-rl-connectailab-rl-v1-roadster-v1-roadster

## Resumen

connectailab-rl-connectailab-rl-v1-roadster-v1-roadster es un agente de aprendizaje por refuerzo profundo entrenado con DQN (Deep Q-Network) para controlar un vehiculo tipo roadster en el entorno AICB-Roadster, un simulador de aterrizaje/control en el que la nave cae invertida 180 grados y debe ser estabilizada. Lo desarrolla el usuario station124512 en el marco de una colaboracion entre CONNECT AI LAB y AI CITY BUILDERS, dentro de su curso de reinforcement learning (quinta leccion). No es un modelo de lenguaje: es una politica neuronal pequena que mapea un estado de 7 dimensiones a una de 4 acciones discretas.

El interes tecnico esta en su simplicidad y en las tecnicas de estabilizacion del entrenamiento aplicadas sobre un DQN basico: Double DQN, soft update de la red objetivo, recorte de gradiente, buffer de experiencias exitosas y curriculum learning. Con solo 200.000 pasos de entrenamiento y una MLP de 7-128-128-4, alcanza un 88 % de exito en 50 episodios no vistos segun declara el autor.

Es relevante como referencia docente y como baseline reproducible para entornos de control continuo-discreto con espacio de acciones pequeno. No obstante, el repositorio tiene 0 descargas, 1 like, 0 GB de peso declarado y carece de licencia e idiomas especificados, por lo que su uso en produccion requiere verificacion previa de los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) como aproximador Q: 7 -> 128 -> 128 -> 4, activacion ReLU |
| Parametros totales | Aproximadamente 18.564 (7x128 + 128 + 128x128 + 128 + 128x4 + 4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entrada fija de 7 valores) |
| Tipos de cuantizacion | no disponible (pesos en precision estandar PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, state_dict cargable con `torch.load`) |

## Arquitectura y entrenamiento

La politica es una red neuronal fully connected de tres capas (7 entradas, dos capas ocultas de 128 unidades con ReLU y 4 salidas Q, una por accion). El estado de entrada combina posicion horizontal, altura, velocidad horizontal, velocidad vertical, inclinacion expresada como seno y coseno, y velocidad de rotacion. Las acciones discretas son: reposo, propulsor izquierdo, propulsor inferior y propulsor derecho.

El entrenamiento usa DQN con varias mejoras: Double DQN para reducir el sesgo de sobreestimacion del valor Q, soft update de la red objetivo (en lugar de copia dura), recorte de gradiente para estabilidad, un buffer de experiencias exitosas que prioriza transiciones con aterrizaje correcto y curriculum learning para incrementar progresivamente la dificultad. Hiperparametros declarados: 200.000 pasos totales, learning rate 0,0005, gamma 0,99, tamano de batch 128, capas ocultas de 128. No se detalla la composicion del dataset (aqui generado por interaccion con el simulador) ni el numero de episodios de entrenamiento.

## Capacidades

- Control de politica discreta en el entorno AICB-Roadster: selecciona una de 4 acciones a partir de 7 observaciones numericas.
- Aterrizaje/estabilizacion de un vehiculo inicialmente invertido 180 grados, segun la descripcion del autor.
- Inferencia ligera en CPU: la red cabe en pocos kilobytes y se ejecuta en microsegundos por paso.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico fuera del bucle de decision del entorno.
- No tiene capacidades multilingues, de vision, audio ni modo de razonamiento explicito.
- Integrable como modulo PyTorch en pipelines de Gymnasium mediante carga directa del state_dict.

## Casos de uso

- Baseline docente en cursos de reinforcement learning: sirve para ilustrar la diferencia entre DQN vanilla y DQN con Double DQN, soft update y curriculum; el codigo de carga es de tres lineas y no requiere GPU.
- Prototipado rapido de entornos de control: permite validar un bucle de entrenamiento/evaluacion en AICB-Roadster antes de escalar a arquitecturas mayores.
- Comparacion de estrategias de exploracion: al ser una politica pequena y rapida, se puede reentrenar decenas de veces para comparar variantes (epsilon-greedy, buffer de exitos, curriculum) con bajo coste computacional.
- Simulacion de agentes en entornos educativos: util para demostrar como una red de 18.000 parametros resuelve una tarea de control no trivial en un simulador tipo videojuego.
- Investigacion en estabilizacion de vuelo/aterrizaje: la tarea de aterrizar un vehiculo invertido es un proxy de problemas de control de actitud; el modelo sirve como referencia de partida.
- Despliegue en sistemas embebidos o CPU-only: por su tamano minimo, puede ejecutarse en dispositivos sin acelerador grafico dentro de un bucle de simulacion en tiempo real.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor | Verificado |
|---|---|---|---|
| Tasa de aterrizaje en 50 episodios no vistos (%) | AICB-Roadster | 88,0 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB (red de ~18.500 parametros en float32, unos 74 KB de pesos); cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, RTX 4090, A100, H100 o cualquier acelerador con PyTorch.
- Cabe en cualquier GPU consumer y en CPU; no requiere CUDA.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `hf_hub_download`), exportacion a TorchScript u ONNX para inferencia embebida. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de RL).
- Latencia y throughput: no disponible de forma oficial; por el tamano de la red se espera latencia de microsegundos por paso en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (agentes DQN para el entorno AICB-Roadster) con parametros, contexto, rendimiento y licencia documentados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una politica entrenada en un simulador concreto, puede sobreajustarse a la distribucion de estados de AICB-Roadster.
- Riesgo de alucinacion: no aplica (no genera texto), pero si existe riesgo de generalizacion pobre fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: la entrada es fija de 7 valores; no procesa lenguaje ni secuencias largas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- El repositorio declara 0 GB de tamano y 0 descargas, y el artefacto `model.pt` no se ha verificado en esta ficha; conviene comprobar su integridad antes de usarlo.
- El resultado del 88 % esta marcado como no verificado (`verified: false`) y procede unicamente del autor.
- La model card esta en coreano y no incluye informacion sobre semillas, numero de episodios de evaluacion ni protocolo estadistico, lo que limita la reproducibilidad.
- No hay garantias de robustez ante cambios en la dinamica del simulador, perturbaciones o variaciones del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/station124512/connectailab-rl-connectailab-rl-v1-roadster-v1-roadster
- Repositorio CONNECT AI LAB: https://github.com/wonseokjung/connect-tycoon
- AI CITY BUILDERS (curso de RL): https://www.aicitybuilders.com/robot
