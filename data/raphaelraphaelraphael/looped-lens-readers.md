# RaphaelRaphaelRaphael/looped-lens-readers

## Resumen

Looped Lens Readers es un conjunto de pesos auxiliares (no un modelo de lenguaje) publicado por el usuario RaphaelRaphaelRaphael para su participacion en el NDIF Looped Lens Challenge. El paquete contiene lectores lineales de rango bajo y una sonda axial disenados para interpretar y guiar la lectura de activaciones del modelo Inkling 2 Mini, un transformer con 48 visitas de capa (las capas 6 a 17 se ejecutan tres veces).

El artefacto resuelve un problema de interpretabilidad y enrutamiento: dado un prompt, decide que tipo de lectura aplicar (pregunta, aritmetica, preferencia propia o enunciado), en que posicion de token leer y en que visitas de capa extraer logits, combinando el logit lens clasico con lectores entrenados (concept reader, arithmetic reader y tuned lens). Su relevancia radica en que demuestra que lectores de rango 32 o mapas afines de 2304x2304 pueden mejorar de forma medible la legibilidad de estados intermedios sin modificar el modelo base.

El repositorio ocupa 0,2 GB y contiene cinco ficheros safetensors versionados (`kind_routes` a `kind_routes_v5`), cada uno anadiendo rutas o lectores sobre la version anterior. No es un modelo generativo: nunca escribe tokens, solo lee activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lectores lineales de rango bajo y sonda axial (transformer de un bloque con weight tying aplicado 4 veces) sobre activaciones de Inkling 2 Mini |
| Parametros totales | No disponible (los tensores se describen por forma: `routes.U`/`routes.V` de rutas x slots x 2304 x 32; `tuned.A` de 2304 x 2304 en float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la sonda axial usa las ultimas 12 posiciones de token y 10 visitas de capa) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors, con `tuned.A` en float16 |
| Idiomas soportados | Ingles como idioma de salida del concept reader; entrenado con enunciados en 11 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (`kind_routes.safetensors` a `kind_routes_v5.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es un **reader** o lente de rango 32 aplicado al estado que entra en una visita de capa concreta: `logits = head(norm(xn + b + (xn V) U^T))`, donde `xn` es el estado escalado a raiz media cuadratica unitaria. Con `U` y `b` inicializados a cero, el lector sin entrenar equivale al logit lens plano. Se usa en la visita 46 (en el signo de interrogacion) y en la visita 36 (en el segundo operando de una suma). La rejilla de visitas cubre 18, 24, 30, 36, 42, 43, 44, 45, 46 y 47.

La **sonda axial** es un transformer pequeno sobre una rejilla de estados (10 visitas de capa por las ultimas 12 posiciones de token), con atencion primero a lo largo de posiciones y luego a lo largo de visitas, un bloque con pesos compartidos aplicado cuatro veces. Solo lee activaciones: elige una de cuatro rutas (pregunta, aritmetica, preferencia propia o enunciado) y, para enunciados, la posicion de token a leer. La version v2 anade `probe.w` y `probe.b`, una sonda lineal sobre el estado de entrada a la visita 24 que reenvia el prompt a la posicion de lectura.

Las versiones posteriores anaden lectores especializados: el **concept reader** (v3) se entreno con 2.022 enunciados cortos propios en once idiomas (opuesto, mes o dia siguiente, suma pequena, color, relacion familiar) para predecir en ingles lo que el modelo va a escribir; el **arithmetic reader** (v4) se entreno con 2.507 sumas de dos pasos en 18 formatos para leer el valor del primer paso, que el modelo calcula pero nunca escribe; y el **tuned lens** (v5, Belrose et al. 2023) es un mapa afine por visita `logits = head(norm(xn + xn A + c))` con `A` de 2304 x 2304 en float16, entrenado con 960 ventanas de 128 tokens de WikiText-103 publico para minimizar la divergencia KL respecto a la distribucion final del modelo. Todo el entrenamiento se hizo con prompts propios y con prompts publicos de TwoHopFact; no se uso ninguna pregunta del reto.

## Capacidades

- Clasificacion de rutas de prompt en cuatro categorias: pregunta, aritmetica, preferencia propia y enunciado.
- Seleccion automatica de la posicion de token a leer y de las visitas de capa relevantes.
- Lectura de logits intermedios mediante logit lens plano, lectores de rango 32 y tuned lens.
- Combinacion de lectores con el logit lens plano sumando log-probabilidades en un unico readout por visita.
- Lectura de conceptos en once idiomas de entrada con salida en ingles (concept reader).
- Lectura del valor intermedio de sumas de dos pasos en 18 formatos (arithmetic reader).
- No soporta generacion de texto, tool calling, agentes ni vision: es un modulo de lectura de activaciones.

## Casos de uso

- Interpretabilidad de modelos looped: inspeccionar que representa Inkling 2 Mini en visitas intermedias (por ejemplo, la visita 36 en sumas) sin reentrenar el modelo base, usando el reader de rango 32.
- Enrutamiento de prompts en pipelines de evaluacion: la sonda axial clasifica cada prompt en una de cuatro rutas y decide la estrategia de lectura, lo que permite automatizar analisis de activaciones sobre lotes heterogeneos.
- Extraccion de valores intermedios en razonamiento aritmetico: el arithmetic reader lee el resultado del primer paso de una suma de dos pasos que el modelo nunca escribe, util para depurar cadenas de calculo.
- Analisis multilingue de conceptos: el concept reader permite comprobar si el modelo representa conceptos como el opuesto o el dia siguiente en once idiomas de entrada, con salida normalizada en ingles.
- Calibracion de logit lens en produccion de investigacion: el tuned lens reduce la KL respecto a la distribucion final entre 3 y 5 veces en cada visita de la rejilla (visita 43: 2,28 frente a 10,37), lo que lo hace adecuado para sustituir al logit lens plano en estudios de trayectoria.
- Evaluacion de hipotesis en benchmarks de dos saltos: la sonda axial selecciona la posicion de lectura en prompts de TwoHopFact, con 72 de 97 enunciados de dos saltos resueltos por un comparador de cadenas fijo en desarrollo.
- Integracion en herramientas de interpretabilidad de NDIF: el codigo de la entrada descarga el fichero safetensors en cada peticion, por lo que el paquete sirve como dependencia directa de un servicio de analisis de activaciones.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| Arithmetic reader en formatos no vistos | 0,88 de prompts retenidos | 0,62 del logit lens plano |
| Arithmetic reader en 600 sumas nunca vistas | 514 aciertos | 295 del logit lens plano (5 opciones, comparador de cadenas fijo) |
| Concept reader en idiomas no vistos con conceptos vistos | 0,93 de 2.022 prompts retenidos | 0,60 del logit lens plano; 0,89 combinado |
| Concept reader con conceptos no vistos | 0,54 | 0,60 del logit lens plano; 0,63 combinado |
| Concept reader en enunciados publicos no vistos | 83 de 88 enunciados simples; 72 de 100 definiciones | 65 y 63 del logit lens plano |
| Tuned lens, KL a la distribucion final (visita 43) | 2,28 | 10,37 del logit lens plano |
| Reader en preguntas no vistas | 75 de 78 | comparador de cadenas fijo |
| Sonda axial en enunciados de dos saltos | 72 de 97 | comparador de cadenas fijo |

Los propios autores advierten de que estas cifras son de desarrollo y no puntuaciones de leaderboard.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, y el tensor mayor es `tuned.A` (2304 x 2304 en float16, unos 10,6 MB), por lo que la huella de los pesos auxiliares es minima.
- El coste real de inferencia lo determina el modelo base Inkling 2 Mini, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles; los tensores caben en cualquier GPU consumer, pero la ejecucion completa depende del modelo base.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el uso previsto es la carga directa de safetensors desde el codigo de la entrada en NDIF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Lens Readers | Lectores y sonda sobre activaciones | No disponible (tensores de rango 32 y mapas 2304 x 2304) | No disponible | MIT | Hugging Face |
| Logit lens plano | Metodo de lectura sin pesos | 0 | No aplica | No aplica | Implementacion estandar |
| Tuned lens (Belrose et al. 2023) | Mapa afine por visita | 2304 x 2304 por visita | No aplica | No disponible | Metodo publicado; pesos no disponibles aqui |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es frente al logit lens plano y al tuned lens generico: el paquete combina ambos y anade lectores especializados por ruta, con mejoras medidas en las pruebas de la seccion anterior.

## Limitaciones y advertencias

- Ajustado y validado sobre conjuntos pequenos de preguntas de una palabra y enunciados de dos saltos; los numeros son de desarrollo, no de leaderboard.
- El concept reader lee conceptos que ha visto en otros enunciados, pero no nombra conceptos nuevos: con conceptos no vistos cae a 0,54 frente a 0,60 del logit lens plano, por lo que debe combinarse con el logit lens.
- El tuned lens se entreno solo con texto de WikiText-103 y no con ningun tipo de pregunta, lo que limita su comportamiento fuera de ese dominio.
- La sonda axial nunca escribe tokens; no debe usarse como generador ni como sustituto de un modelo de lenguaje.
- No hay datos publicados sobre sesgos, alucinacion o cobertura idiomatica mas alla de los once idiomas del concept reader.
- La licencia MIT permite uso comercial, pero el uso depende de la licencia y disponibilidad de Inkling 2 Mini, no detalladas en la informacion proporcionada.
- El codigo de la entrada descarga el safetensors en cada peticion a NDIF, lo que introduce una dependencia de red en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RaphaelRaphaelRaphael/looped-lens-readers
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Tuned lens (Belrose et al. 2023): no disponible en la informacion proporcionada
- Repositorio de codigo de la entrada: no disponible
- Demo: no disponible
