# Rakesh44/odyssey-cybersecurity-lora

## Resumen

`Rakesh44/odyssey-cybersecurity-lora` es un adaptador LoRA experimental en ingles sobre el modelo base `Rakesh44/odyssey`, orientado a explicar controles de seguridad defensivos extraidos de NIST SP 800-53 Rev. 5 (version de catalogacion 5.2.0). El repositorio contiene unicamente los pesos del adaptador (PEFT), no el modelo completo; el modelo base requiere acceso autenticado en el Hub.

El adaptador se ha entrenado con pares de identificador/titulo de control y enunciados o guia asociada, filtrando controles retirados, parametros sin resolver, respuestas duplicadas y secuencias de mas de 512 tokens. El conjunto final tiene 1.187 pares de entrenamiento y 120 de validacion, separados por control padre. Es un proyecto de naturaleza experimental: no se ha ejecutado ningun benchmark independiente de exactitud factual o de seguridad, y el autor documenta fallos en pruebas de humo.

Su relevancia actual es limitada pero acotada a un nicho: demuestra como adaptar un modelo base pequeno (aparentemente del orden de 0,5B, dado el `eos_token_id=50256` tipico de GPT-2, aunque el dato no esta confirmado) a un dominio regulatorio concreto con coste de entrenamiento bajo (una sola RTX 6000 Ada, tres epocas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer autoregresivo del modelo base `Rakesh44/odyssey`; arquitectura del base no disponible |
| Parametros totales | No disponible (solo se publican pesos del adaptador; el tamano del repo se reporta como 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las secuencias de entrenamiento se filtraron a un maximo de 512 tokens |
| Tipos de cuantizacion | No disponible (el codigo de ejemplo carga en BF16, sin cuantizacion) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se carga aparte |

Hiperparametros del adaptador: rango 16, alpha 32, dropout 0.05, aplicado a proyecciones de atencion y MLP.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rank 16, alpha 32, dropout 0.05) inyectado en las proyecciones de atencion y MLP del modelo base `Rakesh44/odyssey`. El entrenamiento se realizo en BF16 con una unica RTX 6000 Ada, batch size 16, tasa de aprendizaje pico de 0.0002 y tres epocas. La funcion de perdida cubre los tokens de la respuesta y el marcador de fin.

El dataset se construyo a partir de NIST SP 800-53 Rev. 5 (release 5.2.0), emparejando identificadores y titulos de control con sus enunciados o guia. Se filtraron controles retirados, parametros sin resolver, respuestas duplicadas y secuencias superiores a 512 tokens, dejando 1.187 pares de entrenamiento y 120 de validacion separados por control padre. La entropia cruzada de validacion (nats por token objetivo) bajo de 3.2107 a 2.7957 tras recargar la epoca 3, checkpoint seleccionado con ese split. No se indica uso de RLHF ni DPO. El repositorio incluye un `audit.json` con la procedencia de los datos.

## Capacidades

- Generacion de texto en ingles con foco en explicaciones de controles defensivos de NIST SP 800-53 (identificador, titulo y enunciado).
- Correspondencia de identificadores de control (por ejemplo AC-6, CP-2(1), PM-6) con texto de guia.
- Formato de respuesta corta tipo pregunta-respuesta (`Question:` / `Answer:`) segun el ejemplo de la model card.
- Generacion determinista disponible via decodificacion greedy (`do_sample=False`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Consulta rapida de controles: dado un identificador como `AC-6`, recuperar un resumen en lenguaje natural de su proposito, util como primer borrador para analistas que ya conocen el catalogo y verifican contra el texto oficial.
- Apoyo a formacion interna: generar explicaciones pedagogicas de controles concretos para material de onboarding en equipos de cumplimiento, siempre con revision humana.
- Borradores de documentacion de cumplimiento: producir texto inicial para politicas internas mapeadas a familias de controles, que luego se edita manualmente.
- Etiquetado asistido de requisitos: clasificar o expandir titulos de control en descripciones mas largas para alimentar un indice de busqueda interno.
- Prototipado de asistentes de seguridad: base para experimentar con pipelines RAG sobre NIST SP 800-53 donde el adaptador aporta estilo de dominio y el contexto se inyecta externamente.
- Investigacion sobre LoRA en dominios regulatorios: referencia reproducible de un ajuste de bajo coste (una GPU, tres epocas) con particion train/val separada por control padre.
- Generacion de preguntas de evaluacion: crear items de examen interno sobre controles NIST para concienciacion, con validacion posterior obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de evaluacion reportados por el autor: entropia cruzada de validacion de 3.2107 a 2.7957 nats por token objetivo tras la epoca 3, y tres pruebas de humo greedy con fallos explicitos: AC-2 repitio texto generico, CP-2(1) produjo una explicacion circular y PM-6 omitio monitorizacion y notificacion. El autor indica que no se ejecuto ningun benchmark independiente de seguridad o exactitud factual.

## Requisitos de hardware

- Entrenamiento documentado: una RTX 6000 Ada (48 GB) en BF16 con batch size 16; el adaptador es pequeno, pero el pico de memoria real no se reporta.
- VRAM para inferencia: no disponible de forma explicita; al cargar en BF16 (sin cuantizacion) depende del modelo base `Rakesh44/odyssey`, cuyos parametros no se detallan. Si el base fuera del orden de 0,5B, cabria en cualquier GPU consumer de 8 GB o mas; no confirmado.
- GPU recomendadas: no disponibles; el unico hardware mencionado es la RTX 6000 Ada para entrenamiento.
- Opciones de despliegue: transformers 4.57.3 junto con peft 0.18.0, segun el ejemplo oficial; no se documentan vLLM, llama.cpp, Ollama ni TGI (el adaptador LoRA requiere fusion o carga con PEFT, no hay GGUF publicado).
- Latencia y throughput: no disponibles.
- Requisito operativo: cuenta autenticada en el Hub para descargar el modelo base (acceso restringido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rakesh44/odyssey-cybersecurity-lora | Adaptador LoRA r16 sobre base no disponible | No disponible (train <=512 tokens) | CE val 2.7957 nats/token; sin benchmark | No disponible | Publico como adaptador; base con acceso restringido |
| Otros adaptadores LoRA de dominio (p. ej. variantes de seguridad sobre modelos pequenos) | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de modelos comparables identificados en la informacion proporcionada; el propio autor no ofrece comparativa con alternativas.

## Limitaciones y advertencias

- Excelente riesgo de alucinacion: el autor advierte que el modelo puede inventar requisitos, repetirse o confundir identificadores de control; las pruebas de humo documentan los tres casos.
- No es apto como fuente autoritativa: toda respuesta debe verificarse contra el texto oficial de NIST SP 800-53 Rev. 5.
- Sin benchmark independiente de exactitud factual ni de seguridad; el rendimiento real fuera del split de validacion es desconocido.
- Solo ingles; no hay soporte multilingue.
- Contexto de entrenamiento limitado a 512 tokens, con ventana de contexto del base no especificada.
- Licencia no disponible: no puede asumirse uso comercial permitido ni condiciones de atribucion; el modelo base ademas exige acceso autenticado, lo que implica condiciones propias.
- Antiguedad y traccion nulas en el Hub: 0 descargas y 0 likes, creado y actualizado el 2026-12-26; se trata de un experimento sin validacion comunitaria.
- El repositorio contiene solo pesos del adaptador; no es desplegable sin acceso al base `Rakesh44/odyssey` en la revision `5906883ff4638e22ad667fd295c0622627cc6c18`.

## Enlaces

- Hugging Face: https://huggingface.co/Rakesh44/odyssey-cybersecurity-lora
- Modelo base: https://huggingface.co/Rakesh44/odyssey
- NIST SP 800-53 Rev. 5 (descarga oficial): https://csrc.nist.gov/projects/risk-management/sp800-53-controls/downloads
