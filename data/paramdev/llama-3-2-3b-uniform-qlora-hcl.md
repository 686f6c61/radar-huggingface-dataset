# ParamDev/llama-3.2-3b-uniform-qlora-hcl

## Resumen

Llama-3.2-3B Uniform QLoRA (Terraform HCL Baseline) es un adaptador LoRA entrenado por ParamDev sobre el modelo base meta-llama/Llama-3.2-3B. Su proposito es la generacion de configuraciones en HCL (HashiCorp Configuration Language) para Terraform, un dominio de sintaxis rigida y gramatica formal estricta. El adaptador se presenta explicitamente como la referencia de "Uniform QLoRA" de 28 capas dentro de un estudio denominado SynLoRA, que evalua el ajuste fino eficiente de parametros con seleccion de capas sobre gramaticas formales.

Tecnicamente no es un modelo completo, sino un checkpoint PEFT (adaptador) que requiere cargar el modelo base Llama-3.2-3B y aplicar el adaptador mediante la libreria `peft`. El entrenamiento emplea QLoRA de 4 bits con rango r=16 y alpha=32, aplicado de forma uniforme a las 28 capas del transformer, sobre el dataset SASVAAI/terraform-multicloud con 1.800 ejemplos de entrenamiento y 200 de validacion.

Su relevancia es acotada y experimental: sirve como linea base reproducible para comparar estrategias de ajuste fino selectivo por capas en tareas de generacion con sintaxis restringida. No esta pensado como modelo de proposito general ni para despliegue en produccion sin validacion posterior con las herramientas nativas de Terraform.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.2-3B) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA ocupa aproximadamente 0,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de secuencia de entrenamiento; el contexto nativo del modelo base Llama-3.2-3B no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-3B, un transformer decoder-only de 3.000 millones de parametros con 28 capas. El ajuste se realiza mediante QLoRA de 4 bits con aplicacion uniforme del adaptador en las 28 capas del transformer, con rango r=16 y lora_alpha=32. La secuencia de entrenamiento es de 1.024 tokens, con 3 epocas, batch de 2 por dispositivo y 8 pasos de acumulacion de gradiente (batch efectivo de 16), tasa de aprendizaje de 2e-4 con decaimiento coseno.

El dataset de entrenamiento es SASVAAI/terraform-multicloud, con 1.800 ejemplos de entrenamiento y 200 de validacion, particionados de forma disjunta por repositorio para evitar fuga de memorizacion entre ficheros. La evaluacion se realiza con el parser `hcl2.loads()` sobre cuatro comprobaciones estructurales y semanticas: tasa de paso AST estricta sobre la salida sin modificar, tasa de paso AST tras eliminar los bloques de codigo Markdown, coincidencia de bloques raiz y coincidencia semantica exacta del tipo de recurso de nube objetivo. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto tecnico especializado en configuraciones Terraform HCL.
- Generacion de sintaxis formal rigida con estructura de bloques HCL (recursos, proveedores, variables).
- Generacion condicionada a tipos de recurso de nube especificos (coincidencia semantica exacta evaluada).
- Soporte de generacion estructurada (tag `structured-generation` en el modelo).
- Capacidad multilingue limitada: el modelo declara unicamente ingles.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de esqueletos de configuracion Terraform: el adaptador produce bloques HCL con estructura de recursos y proveedores, util como punto de partida que el ingeniero revisa y completa antes de aplicar.
- Benchmarking academico de PEFT: sirve como linea base uniforme de 28 capas para comparar contra variantes de ajuste selectivo por capas en el estudio SynLoRA.
- Investigacion sobre generacion con sintaxis restringida: permite medir tasas de validez AST con `hcl2.loads()` sobre gramaticas formales, un caso de estudio reproducible de generacion estructurada.
- Generacion de configuraciones multicloud de ejemplo: al estar entrenado sobre terraform-multicloud, puede producir plantillas para distintos proveedores cloud que luego se validan con `terraform validate`.
- Aumento de datos para pipelines de infraestructura como codigo: las salidas validas pueden servir como ejemplos sinteticos en la construccion de datasets de HCL, siempre tras pasar el parser y la validacion de Terraform.
- Educacion y demostraciones de QLoRA: el adaptador es ligero (0,1 GB) y facil de cargar con `peft` sobre el modelo base, lo que lo hace adecuado para talleres y demos de ajuste fino eficiente de parametros.
- Pruebas de regresion de parsers HCL: las salidas del modelo, validas o no, pueden emplearse como corpus de casos limite para probar la robustez de herramientas de analisis de HCL.

## Benchmarks y rendimiento

La model card describe la metodologia de evaluacion (tasa de paso AST estricta, tasa de paso AST tras limpieza de fences, coincidencia de bloque raiz y coincidencia semantica exacta de tipo de recurso) pero no publica los valores numericos obtenidos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama-3.2-3B en bfloat16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion de 4 bits se reduce a unos 2-3 GB, mas el overhead del adaptador LoRA, que es minimo (0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en bfloat16 (RTX 3070/4060 Ti o superiores); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: carga mediante `transformers` + `peft` (metodo documentado en la model card); para servicio en produccion se puede fusionar el adaptador con el modelo base y servir con vLLM, TGI o llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParamDev/llama-3.2-3b-uniform-qlora-hcl | 3B (base) + adaptador LoRA | 1.024 tokens de entrenamiento | Adaptador QLoRA para HCL/Terraform | no disponible | Hugging Face (42 descargas) |
| meta-llama/Llama-3.2-3B | 3B | no disponible en la informacion proporcionada | Modelo base de proposito general | Llama 3.2 Community License | Hugging Face |
| Adaptadores QLoRA especializados en codigo (genericos) | 3B-7B (base) | variable | Ajuste fino para generacion de codigo | variable segun autor | Hugging Face |

La comparativa se limita al modelo base y a la categoria generica de adaptadores QLoRA, ya que en la informacion proporcionada no se identifican adaptadores publicos equivalentes especificos para Terraform HCL.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y cargar meta-llama/Llama-3.2-3B, con las obligaciones de licencia que ello conlleva.
- La licencia del adaptador no esta declarada; la licencia del modelo base (Llama 3.2 Community License) impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue.
- Entrenado unicamente en ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- Secuencia de entrenamiento de solo 1.024 tokens: las configuraciones HCL largas pueden exceder el regimen para el que fue ajustado.
- Riesgo de alucinacion de recursos, atributos o proveedores inexistentes en HCL; la propia model card advierte de que las salidas deben validarse con `terraform validate` y `terraform plan` antes de cualquier uso real de infraestructura.
- Ambito declarado academico y de benchmarking; no esta disenado ni validado para produccion.
- El dataset de entrenamiento es pequeno (1.800 ejemplos), lo que limita la cobertura de proveedores y patrones de configuracion.
- Sin datos publicados de benchmarks: no es posible cuantificar su calidad frente a alternativas sin ejecutar la evaluacion descrita en la model card.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParamDev/llama-3.2-3b-uniform-qlora-hcl
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/SASVAAI/terraform-multicloud
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de Terraform (validacion de HCL): https://developer.hashicorp.com/terraform/cli/commands/validate
