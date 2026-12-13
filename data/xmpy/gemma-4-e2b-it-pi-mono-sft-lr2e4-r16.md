# xmpy/gemma-4-E2B-it-pi-mono-sft-lr2e4-r16

## Resumen

El modelo `xmpy/gemma-4-E2B-it-pi-mono-sft-lr2e4-r16` es un adaptador LoRA publicado por el usuario xmpy en Hugging Face, obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-E2B-it`. Se trata, por tanto, de un artefacto de pesos delta (PEFT) y no de un modelo completo: para utilizarlo es necesario cargar primero el modelo base de Google y aplicar el adaptador encima. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador de rango 16.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: la model card del autor es la plantilla por defecto de Hugging Face sin rellenar, no se declaran datos de entrenamiento, hiperparametros completos, idiomas ni licencia, y el modelo registra cero descargas y cero likes en el momento de la consulta. El identificador sugiere un ajuste con learning rate 2e-4 y rango LoRA 16, y el sufijo "pi-mono" apunta a un dataset o tarea especifica no documentada.

En consecuencia, esta ficha describe lo que se puede verificar (formato, modelo base, libreria y fecha) y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado. No debe interpretarse como una evaluacion de calidad del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base google/gemma-4-E2B-it) |
| Parametros totales | No disponible (el adaptador ocupa ~0,1 GB en el repo; el modelo base no se especifica en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones que soporte la libreria de destino) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base google/gemma-4-E2B-it |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (segun el sufijo `r16` del identificador) entrenado con SFT mediante la libreria TRL y gestionado con PEFT 0.22.0. La arquitectura subyacente es la del modelo base `google/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4 en su variante "E2B" e instruida; no se dispone de detalles publicados sobre numero de capas, dimension oculta, atencion o contexto en la informacion proporcionada.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el numero de pasos, el hardware utilizado ni si se aplicaron tecnicas adicionales como DPO o RLHF. El unico hiperparametro inferible del nombre es el learning rate (2e-4) y el rango LoRA (16); el resto de la configuracion de entrenamiento no esta documentada. El sufijo "pi-mono" del identificador no se explica en la model card.

## Capacidades

- Generacion de texto conversacional: hereda la capacidad del modelo base instruido, aunque el ajuste puede haberla especializado o degradado en dominios no documentados.
- Razonamiento y matematicas: no verificable sin evaluacion; depende integramente del modelo base.
- Generacion de codigo: no verificable; depende del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas por el autor.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de ajustes sobre Gemma 4: el adaptador sirve como ejemplo reproducible de un pipeline SFT con TRL y PEFT sobre un modelo Gemma 4, util para equipos que quieran replicar la receta con su propio dataset.
- Experimentacion academica con LoRA de rango 16: permite estudiar el efecto de un learning rate de 2e-4 sobre un base instruido en tareas concretas, siempre que se disponga de un conjunto de evaluacion propio.
- Base para comparativas de adaptadores: al ser un checkpoint pequeno (0,1 GB), se puede cargar y descargar rapidamente para comparar frente a otros adaptadores del mismo modelo base.
- Fine-tuning incremental: puede servir como punto de partida para un segundo ajuste o para fusionar los pesos con el base y evaluar el resultado en una tarea interna.
- Pruebas de infraestructura PEFT: util para validar el flujo de carga de adaptadores con `peft` y `transformers` en entornos de CI antes de desplegar adaptadores propios.
- Docencia y formacion: ejemplo didactico de como se estructura un repositorio de adaptador LoRA en Hugging Face (configuracion, safetensors, tags de base_model).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador en si ocupa ~0,1 GB y se suma a la huella del base.
- GPU recomendadas: no disponible; depende del tamano del modelo base google/gemma-4-E2B-it, que no se especifica en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no verificable sin conocer el tamano del base.
- Opciones de despliegue: carga via `peft` + `transformers` (libreria declarada); el base podria servirse con vLLM, TGI o llama.cpp si se fusionan los pesos, pero no hay confirmacion en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xmpy/gemma-4-E2B-it-pi-mono-sft-lr2e4-r16 | Adaptador LoRA (SFT) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it | Modelo base instruido | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face (referenciado como base) |
| Otros adaptadores LoRA sobre Gemma 4 | Adaptadores PEFT | Variable | Heredado del base | Depende del autor | No disponible |

No se dispone de datos de rendimiento ni de especificaciones del base para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay informacion sobre datos, sesgos, evaluacion ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; ademas, la licencia del adaptador no puede ser mas permisiva que la del modelo base Gemma, que debe verificarse por separado.
- Riesgo de alucinacion: inherente al modelo base; el ajuste SFT no documentado puede incrementarlo o reducirlo sin que sea verificable.
- Sesgos conocidos: no documentados por el autor; deben asumirse los del modelo base.
- Limitaciones de contexto e idioma: no declaradas; dependen del base.
- Cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- El identificador sugiere hiperparametros concretos (lr 2e-4, rango 16) pero no se publica la configuracion completa de entrenamiento, lo que dificulta la reproducibilidad.
- No apto para produccion sin una evaluacion propia previa y sin claridad sobre la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-sft-lr2e4-r16
- Modelo base referenciado: https://huggingface.co/google/gemma-4-E2B-it
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
