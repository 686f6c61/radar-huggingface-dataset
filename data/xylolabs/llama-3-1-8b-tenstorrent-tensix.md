# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix es una version cuantizada de meta-llama/Llama-3.1-8B publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el formato de bloque de coma flotante (block-floating-point) de la propia plataforma. El modelo conserva la arquitectura transformer densa de 8.000 millones de parametros y la ventana de contexto de 128.000 tokens de Llama 3.1, pero redistribuye los pesos en tiles Tensix empaquetados con una precision por carpeta: `bfloat4_b`/`bfloat8_b` en atencion y MLP, y `bf16` en el resto.

La relevancia de esta ficha es practica: permite ejecutar un 8B de uso general sobre aceleradores Tenstorrent sin pasar por GPUs NVIDIA, con dos variantes de cuantizacion (BFP4 y BFP8) que reducen el peso empaquetado a 6,985 GB y 9,535 GB respectivamente. El autor publica metricas de divergencia KL frente a BF16 y rendimiento medido en Blackhole p300c, incluyendo energia por token, lo que permite evaluar el coste real de despliegue en produccion.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), cuantizado en tiles Tensix |
| Parametros totales | 8.000 millones (modelo base Llama-3.1-8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base Llama-3.1-8B) |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b`, `bf16` (block-floating-point por tiles Tensix) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repositorio | 14,4 GB |
| Variantes | BFP4 (6,985 GB empaquetado), BFP8 (9,535 GB empaquetado) |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (Tensix NPU) |

## Arquitectura y entrenamiento

El modelo no introduce cambios arquitectonicos respecto a Llama-3.1-8B: es un transformer denso con atencion multi-cabeza agrupada (GQA) y las capas habituales de atencion, MLP y embeddings. La particularidad esta en el proceso de cuantizacion: Xylolabs aplica un esquema de block-floating-point (BFP) adaptado a los tiles Tensix, con precisiones distintas por bloque segun su sensibilidad. En la variante BFP4, las proyecciones de atencion y las puertas/ups del MLP usan `bfloat4_b`, la proyeccion down del MLP usa `bfloat8_b` y el resto queda en `bf16`. En la variante BFP8, atencion y MLP usan `bfloat8_b` y el resto `bf16`.

El autor reporta la divergencia KL frente al BF16 original sobre 8.184 posiciones extraidas de WikiText-2 test y Wikipedia en coreano: 0,03860 para BFP4 y 0,00095 para BFP8. No se detalla en la informacion disponible el proceso de calibracion (si se trata de GPTQ, AWQ o una calibracion propia), ni el numero de tokens de entrenamiento del modelo base, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card de meta-llama/Llama-3.1-8B y no se reproducen aqui.

La innovacion tecnica destacable es el empaquetado en tiles Tensix compatible con `tt-metal`, `ttnn` y `tt-forge`, junto con la herramienta `tensix-bfp-gptq` para desempaquetar de vuelta a BF16. El autor publica verificacion de fidelidad: en 1 chip y 2 chips con decodificacion greedy de 32 tokens, la salida coincide 32/32 con transformers y el PCC por capa es >= 0,999978.

## Capacidades

- Generacion de texto autoregresiva en 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento general y respuesta a instrucciones, heredados del modelo base Llama-3.1-8B.
- Generacion de codigo y matematicas basicas, segun el perfil del modelo base.
- Capacidades multilingues limitadas a los ocho idiomas declarados; el resto de idiomas no estan garantizados.
- No se declara soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.
- Inferencia optimizada para NPU Tensix con decodificacion trazada (`plain traced decode`, MTP desactivado en las mediciones).
- Desempaquetado a BF16 para su uso en otros entornos mediante `tensix-bfp-gptq`.

## Casos de uso

- Despliegue en servidores con NPU Tenstorrent: el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner` sobre Wormhole o Blackhole, lo que permite servir un 8B en infraestructura no-NVIDIA con un consumo medido de 79,8 W (BFP4, 1 chip) y 1,101 J/token.
- Inferencia de bajo consumo energetico en edge o entornos con restricciones termicas: la variante BFP4 en un solo chip Blackhole p300c con limite de 180 W ofrece 57,48 tok/s en `tg128` y 72,53 tok/s sostenidos, con 1,101 J/token, adecuado para cargas continuas donde la eficiencia energetica es el criterio principal.
- Servicio de chat multilingue para los ocho idiomas soportados: el modelo conserva la ventana de contexto del base Llama 3.1 y puede gestionar conversaciones multi-turno en ingles, espanol, aleman, frances, italiano, portugues, hindi y tailandes.
- Escalado horizontal con tensor parallelism: el autor reporta configuraciones de 2 y 4 chips con TP2 y TP4, alcanzando 98,83 tok/s y 105,97 tok/s en `tg128` respectivamente, lo que permite ajustar throughput segun demanda.
- Evaluacion de cuantizacion en produccion: al publicar KL frente a BF16 y fidelidad greedy 32/32, el modelo sirve como referencia para decidir entre BFP4 (menor huella, mayor divergencia) y BFP8 (mayor huella, KL de 0,00095).
- Investigacion en aceleradores abiertos: al estar empaquetado para `tt-metal`, `ttnn` y `tt-forge`, es util para equipos que desarrollan kernels o pipelines sobre el stack de Tenstorrent y necesitan un modelo de referencia con metricas reproducibles.
- Generacion de codigo y texto tecnico en entornos con NPU dedicada: el modelo base Llama-3.1-8B tiene buen desempeno en generacion de codigo, y la variante BFP8 conserva una divergencia muy baja (KL 0,00095) frente a BF16, lo que reduce el riesgo de degradacion en tareas sensibles a la precision.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Divergencia frente a BF16 (KL sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| BFP4 | 6,985 | 0,03860 |
| BFP8 | 9,535 | 0,00095 |

Fidelidad: en 1 y 2 chips, la decodificacion greedy de 32 tokens coincide 32/32 con transformers y el PCC por capa es >= 0,999978. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No es un modelo pensado para GPU NVIDIA/AMD en su formato empaquetado.
- Huella de pesos empaquetados: 6,985 GB (BFP4) y 9,535 GB (BFP8); el repositorio completo ocupa 14,4 GB.
- Configuracion minima medida: 1 chip Blackhole p300c (limite de placa 180 W), con 79,8 W (BFP4) y 84,4 W (BFP8) de consumo en las pruebas.
- Configuraciones escaladas: 2 chips con TP2 (BFP4) y 4 chips con TP4 (BFP8), con 139,3 W y 224,1 W respectivamente.
- No cabe en GPU consumer: el formato de pesos es especifico de Tensix y requiere las herramientas de Tenstorrent.
- Despliegue: `tensix-runner` (cliente de ejecucion) con `tensix-kernels` y TT-NN 0.83.0; descarga con `hf download` incluyendo la carpeta `bfp4-packed/*` o `bfp8-packed/*`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` mediante `tensix-bfp-gptq`, util para reutilizar los pesos en otros entornos.
- Throughput y latencia: ver tabla de benchmarks; el prefill varia de 2.767,92 tok/s (1 chip BFP4) a 7.014,75 tok/s (4 chips BFP8).
- No se dispone de datos de latencia por token individual ni de VRAM en el sentido habitual (el modelo usa memoria de la NPU, no VRAM de GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix (BFP4/BFP8) | 8B | no disponible en la ficha | Tiles Tensix (BFP4/BFP8), NPU Tenstorrent | llama3.1 | Hugging Face, 96 descargas |
| meta-llama/Llama-3.1-8B (BF16 original) | 8B | 128.000 tokens (segun model card de Meta) | safetensors BF16, GPU/CPU | llama3.1 | Hugging Face, ampliamente usado |
| Llama-3.1-8B en GGUF (p. ej. Q4_K_M) | 8B | 128.000 tokens | GGUF, llama.cpp/Ollama | llama3.1 | Multiples repositorios comunitarios |

La comparativa se limita al ecosistema Llama 3.1 porque el modelo es una cuantizacion del base: la diferencia principal frente al BF16 original y a las variantes GGUF es el hardware objetivo (NPU Tensix en lugar de GPU/CPU) y el esquema de cuantizacion (block-floating-point por tiles en lugar de cuantizacion entera o GGUF). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Divergencia de cuantizacion: BFP4 presenta un KL medio de 0,03860 frente a BF16, unas 40 veces mayor que BFP8 (0,00095); para tareas sensibles a la precision conviene usar BFP8 o desempaquetar a BF16.
- Dependencia de hardware: el modelo solo se ejecuta en NPU Tensix (Wormhole, Blackhole) con `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; no es portable a GPU sin desempaquetar a BF16.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia: Llama 3.1 Community License y Acceptable Use Policy; el uso comercial esta sujeto a los terminos de dicha licencia, no es una licencia permisiva tipo Apache o MIT.
- Idiomas: solo se declaran ocho idiomas; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente al modelo base Llama-3.1-8B; la cuantizacion puede incrementarlo ligeramente, especialmente en BFP4.
- Contexto: la informacion disponible no detalla la longitud de contexto efectiva tras la cuantizacion; se asume la del modelo base, pero no esta verificada en la ficha.
- Metricas: los benchmarks publicados se limitan a KL, throughput y energia; no hay evaluaciones de calidad tipo MMLU o HumanEval en la informacion disponible.
- Adopcion limitada: 96 descargas y 0 likes en el momento de la consulta, lo que sugiere un ecosistema de usuarios reducido y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/USE_POLICY.md
