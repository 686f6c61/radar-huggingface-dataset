# quantalotus/SmolLM2-135M-int4-scratch

## Resumen

SmolLM2-135M-int4-scratch es un repositorio alojado en Hugging Face por el usuario quantalotus que se presenta explicitamente como un fixture sintetico de pruebas, no como un modelo entrenado y publicado. La model card indica que no se entreno ni publico ningun modelo derivado: el checkpoint real al que hace referencia es SmolLM2-135M-Instruct, desarrollado por Hugging Face (HuggingFaceTB), y cualquier uso o evaluacion debe remitirse a ese modelo original y a su licencia.

El proposito declarado del repositorio es servir como referencia ligera para probar herramientas de cuantizacion, en concreto flujos de cuantizacion a int4 desde cero (scratch). Por tanto, su interes es fundamentalmente de ingenieria: permite validar pipelines de conversion, carga y validacion de pesos cuantizados sin depender de un modelo grande.

Dado que se trata de un fixture ficticio, no hay informacion verificable sobre arquitectura propia, datos de entrenamiento, benchmarks ni licencia del artefacto publicado. Los datos tecnicos que se recogen a continuacion corresponden al modelo base referenciado (SmolLM2-135M-Instruct) y se marcan como no disponibles cuando no han sido confirmados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base referenciado es un transformer decoder-only de la familia SmolLM2) |
| Parametros totales | no disponible (el modelo base referenciado tiene 135M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (segun el nombre del repositorio); no se detalla el esquema exacto |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del modelo upstream) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura o el entrenamiento del artefacto publicado. La model card es explicita: se trata de un fixture de repositorio ficticio y no se entreno ni publico ningun modelo derivado. El nombre del repositorio sugiere un proceso de cuantizacion a int4 realizado "from scratch", es decir, sin partir de un checkpoint ya cuantizado, pero no se documentan el algoritmo, el calibrado, el tamano de grupo ni el esquema de cuantizacion empleados.

El modelo base declarado es HuggingFaceTB/SmolLM2-135M-Instruct, un modelo pequeno de la familia SmolLM2 de Hugging Face orientado a instrucciones. Cualquier dato sobre datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion (RLHF, DPO) debe consultarse en la model card del modelo upstream, no en este repositorio.

## Capacidades

- No hay capacidades verificadas para este repositorio, al ser un fixture sintetico sin modelo derivado real.
- El modelo base referenciado (SmolLM2-135M-Instruct) esta orientado a seguir instrucciones, pero no se detallan en la informacion proporcionada sus capacidades concretas de codigo, matematicas o razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Pruebas de herramientas de cuantizacion: el repositorio sirve como fixture para validar pipelines que convierten pesos a int4 desde cero, comprobando que la carga, la forma de los tensores y los metadatos son correctos.
- Integracion continua de librerias de cuantizacion: util como caso de prueba reproducible en suites de CI para detectar regresiones en herramientas como GPTQ, AWQ o similares, sin necesidad de descargar modelos grandes.
- Validacion de scripts de conversion y exportacion: permite comprobar que un conversor genera artefactos con la estructura esperada antes de aplicarlo a checkpoints reales.
- Desarrollo de utilidades de inspeccion de checkpoints: sirve para probar herramientas que leen configuracion, tokenizer y pesos de un repositorio Hugging Face.
- Formacion y documentacion: adecuado como ejemplo didactico de como se estructura un repositorio de cuantizacion y que metadatos debe incluir.
- Pruebas de carga en entornos con recursos limitados: al tratarse de un artefacto ligero, permite ensayar flujos de descarga y carga en maquinas modestas antes de escalar al modelo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio; para el modelo base de 135M en int4 el requisito seria muy bajo, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del modelo base referenciado, previsiblemente cabria en GPU de consumo, pero es una inferencia no verificada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Al tratarse de un fixture sintetico sin modelo derivado real, no procede una comparativa de rendimiento. Como referencia, el modelo base declarado es SmolLM2-135M-Instruct de Hugging Face, y cualquier comparacion deberia hacerse contra ese checkpoint y no contra este repositorio.

## Limitaciones y advertencias

- El repositorio es un fixture ficticio: no contiene un modelo entrenado ni publicado, por lo que no debe usarse en produccion ni citarse como modelo real.
- La model card remite explicitamente a la licencia y condiciones de acceso del modelo upstream; no se declara licencia propia.
- No hay informacion sobre sesgos, riesgo de alucinacion o limitaciones de contexto o idioma de este artefacto.
- Cualquier evaluacion de calidad, seguridad o comportamiento debe realizarse sobre SmolLM2-135M-Instruct y su model card oficial.
- El esquema de cuantizacion int4 no esta documentado, lo que impide garantizar la fidelidad numerica de los pesos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quantalotus/SmolLM2-135M-int4-scratch
- Modelo base referenciado: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Ficheros del modelo upstream: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/main
